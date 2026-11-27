"""Internal terminal setup, single-key input, and cleanup."""

import os
import sys
from collections.abc import Callable, Generator
from contextlib import contextmanager


@contextmanager
def terminal_keys() -> Generator[Callable[[], str] | None, None, None]:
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
def windows_keys() -> Generator[Callable[[], str] | None, None, None]:
    import ctypes
    import msvcrt
    from ctypes import wintypes
    from time import sleep

    console = ctypes.windll.kernel32
    handle = wintypes.HANDLE(msvcrt.get_osfhandle(sys.stdout.fileno()))
    mode = wintypes.DWORD()
    if not console.GetConsoleMode(handle, ctypes.byref(mode)):
        yield None
        return
    # ENABLE_PROCESSED_OUTPUT | ENABLE_VIRTUAL_TERMINAL_PROCESSING
    if not console.SetConsoleMode(handle, mode.value | 0x0005):
        yield None
        return

    def read_key() -> str:
        # Keep Python able to process Ctrl+C while waiting for a key.
        while not msvcrt.kbhit():
            sleep(0.01)
        key = msvcrt.getwch()
        if key in ("\x00", "\xe0"):
            msvcrt.getwch()  # Consume the second part of a special key.
            return "\x00"
        return key

    try:
        yield read_key
    finally:
        console.SetConsoleMode(handle, mode)


@contextmanager
def posix_keys() -> Generator[Callable[[], str], None, None]:
    import termios
    import tty
    from select import select

    fd = sys.stdin.fileno()
    settings = termios.tcgetattr(fd)

    def read_key() -> str:
        key = os.read(fd, 1)
        if key == b"\x1b" and select([fd], [], [], 0.03)[0]:
            prefix = os.read(fd, 1)
            # Ignore arrow and function key sequences as a unit.
            if prefix in (b"[", b"O"):
                while select([fd], [], [], 0.03)[0]:
                    part = os.read(fd, 1)
                    if not b" " <= part <= b"?":
                        break
        return key.decode("ascii", errors="replace")

    try:
        tty.setcbreak(fd, termios.TCSANOW)
        yield read_key
    finally:
        termios.tcsetattr(fd, termios.TCSAFLUSH, settings)
