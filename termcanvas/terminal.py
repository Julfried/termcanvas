"""Internal terminal setup, single-key input, and cleanup."""

import os
import sys
from codecs import getincrementaldecoder
from collections.abc import Callable, Generator
from contextlib import contextmanager
from math import ceil
from time import monotonic

from .keys import FUNCTION_KEYS, Key, character_key

ESC = "\033"

# A reader takes a wait limit in seconds. An empty string means it timed out.
KeyReader = Callable[[float | None], str | None]

WINDOWS_KEYS = {
    0x08: Key.BACKSPACE,
    0x09: Key.TAB,
    0x0D: Key.ENTER,
    0x1B: Key.ESCAPE,
    0x20: Key.SPACE,
    0x21: Key.PAGE_UP,
    0x22: Key.PAGE_DOWN,
    0x23: Key.END,
    0x24: Key.HOME,
    0x25: Key.LEFT,
    0x26: Key.UP,
    0x27: Key.RIGHT,
    0x28: Key.DOWN,
    0x2D: Key.INSERT,
    0x2E: Key.DELETE,
    **dict(enumerate(FUNCTION_KEYS, start=0x70)),
}
ANSI_KEYS = {
    b"A": Key.UP,
    b"B": Key.DOWN,
    b"C": Key.RIGHT,
    b"D": Key.LEFT,
    b"F": Key.END,
    b"H": Key.HOME,
    b"Z": Key.TAB,
    **dict(zip((b"P", b"Q", b"R", b"S"), FUNCTION_KEYS[:4])),
}
ANSI_TILDE_KEYS = {
    b"1": Key.HOME,
    b"2": Key.INSERT,
    b"3": Key.DELETE,
    b"4": Key.END,
    b"5": Key.PAGE_UP,
    b"6": Key.PAGE_DOWN,
    b"7": Key.HOME,
    b"8": Key.END,
    **dict(zip(
        (b"11", b"12", b"13", b"14", b"15", b"17", b"18", b"19", b"20", b"21", b"23", b"24"),
        FUNCTION_KEYS,
    )),
}


@contextmanager
def terminal_keys() -> Generator[KeyReader | None, None, None]:
    if (
        not sys.stdin.isatty()
        or not sys.stdout.isatty()
        or os.environ.get("TERM") == "dumb"
    ):
        yield None
    elif os.name == "nt":
        with windows_keys() as read_key:
            yield read_key
    else:
        with posix_keys() as read_key:
            yield read_key


@contextmanager
def windows_keys() -> Generator[KeyReader | None, None, None]:
    import ctypes
    import msvcrt
    from ctypes import wintypes

    class KeyEvent(ctypes.Structure):
        _fields_ = [
            ("pressed", wintypes.BOOL),
            ("repeats", wintypes.WORD),
            ("virtual_key", wintypes.WORD),
            ("scan_code", wintypes.WORD),
            ("character", wintypes.WORD),
            ("control_state", wintypes.DWORD),
        ]

    class InputRecord(ctypes.Structure):
        # The key event has the same size and alignment as the Win32 event union.
        _fields_ = [("event_type", wintypes.WORD), ("key", KeyEvent)]

    console = ctypes.WinDLL("kernel32", use_last_error=True)
    input_handle = wintypes.HANDLE(msvcrt.get_osfhandle(sys.stdin.fileno()))
    output_handle = wintypes.HANDLE(msvcrt.get_osfhandle(sys.stdout.fileno()))
    input_mode = wintypes.DWORD()
    output_mode = wintypes.DWORD()
    if not console.GetConsoleMode(input_handle, ctypes.byref(input_mode)):
        yield None
        return
    if not console.GetConsoleMode(output_handle, ctypes.byref(output_mode)):
        yield None
        return
    # ENABLE_PROCESSED_OUTPUT | ENABLE_VIRTUAL_TERMINAL_PROCESSING
    if not console.SetConsoleMode(output_handle, output_mode.value | 0x0005):
        yield None
        return

    record = InputRecord()
    count = wintypes.DWORD()
    repeats = 0
    last_key: str = Key.UNKNOWN
    # Windows reports Unicode as UTF-16 code units.
    decode = getincrementaldecoder("utf-16-le")(errors="replace")

    def read_key(timeout: float | None) -> str | None:
        nonlocal repeats, last_key
        deadline = monotonic() + timeout if timeout is not None else None
        while not repeats:
            # A timeout lets Python process Ctrl+C while waiting for input.
            wait = 50
            if deadline is not None:
                remaining = deadline - monotonic()
                if remaining <= 0:
                    return ""
                wait = min(wait, ceil(remaining * 1000))
            ready = console.WaitForSingleObject(input_handle, wait)
            if ready == 258:  # WAIT_TIMEOUT
                continue
            if ready != 0 or not console.ReadConsoleInputW(
                input_handle, ctypes.byref(record), 1, ctypes.byref(count)
            ):
                raise ctypes.WinError(ctypes.get_last_error())
            if record.event_type != 1 or not record.key.pressed:  # KEY_EVENT
                continue

            event = record.key
            if event.virtual_key in (0x10, 0x11, 0x12):  # Shift, Ctrl, Alt
                continue

            key = WINDOWS_KEYS.get(event.virtual_key)
            if key is not None:
                last_key = key
            elif event.character:
                text = decode.decode(event.character.to_bytes(2, "little"))
                if not text:
                    continue
                last_key = character_key(text[-1])
            else:
                last_key = Key.UNKNOWN
            repeats = max(1, event.repeats)

        repeats -= 1
        return last_key

    try:
        yield read_key
    finally:
        console.SetConsoleMode(output_handle, output_mode)


@contextmanager
def posix_keys() -> Generator[KeyReader, None, None]:
    import termios
    import tty
    from select import select

    fd = sys.stdin.fileno()
    settings = termios.tcgetattr(fd)
    decode = getincrementaldecoder(sys.stdin.encoding or "utf-8")(errors="replace")
    pending_bytes = b""
    pending_text = ""

    def escape_key() -> Key:
        nonlocal pending_bytes
        prefix = timed_byte()
        if prefix not in (b"[", b"O"):
            pending_bytes = prefix
            return Key.ESCAPE

        part = timed_byte()
        if prefix == b"[" and part == b"[":  # Linux console F1 through F5
            part = timed_byte()
            if part and part in b"ABCDE":
                return FUNCTION_KEYS[part[0] - ord("A")]
            pending_bytes = part
            return Key.UNKNOWN

        parameters = bytearray()
        while part and b" " <= part <= b"?" and len(parameters) < 32:
            parameters.extend(part)
            part = timed_byte()
        if not part or not b"@" <= part <= b"~":
            pending_bytes = part
            return Key.UNKNOWN
        if part == b"~":
            number = bytes(parameters).split(b";", 1)[0]
            return ANSI_TILDE_KEYS.get(number, Key.UNKNOWN)
        return ANSI_KEYS.get(part, Key.UNKNOWN)

    def timed_byte() -> bytes:
        return os.read(fd, 1) if select([fd], [], [], 0.03)[0] else b""

    def read_key(timeout: float | None) -> str | None:
        nonlocal pending_bytes, pending_text
        deadline = monotonic() + timeout if timeout is not None else None
        while not pending_text:
            if not pending_bytes and deadline is not None:
                remaining = max(0, deadline - monotonic())
                if not select([fd], [], [], remaining)[0]:
                    return ""
            byte = pending_bytes or os.read(fd, 1)
            pending_bytes = b""
            if not byte:
                return None
            if byte == b"\x1b":
                decode.reset()
                return escape_key()
            pending_text = decode.decode(byte)
        character, pending_text = pending_text[0], pending_text[1:]
        return character_key(character)

    try:
        tty.setcbreak(fd, termios.TCSANOW)
        yield read_key
    finally:
        termios.tcsetattr(fd, termios.TCSAFLUSH, settings)
