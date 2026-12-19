"""Collect terminal input independently of the game loop."""

from collections import deque
from threading import Condition, Event, Thread

from .terminal import KeyReader


class KeyBuffer:
    """Start background collection on the first batch read."""

    def __init__(self, reader: KeyReader) -> None:
        self.reader = reader
        self.keys: deque[str] = deque()
        self.ready = Condition()
        self.stop = Event()
        self.thread: Thread | None = None
        self.ended = False
        self.error: Exception | None = None

    def _collect(self) -> None:
        try:
            while not self.stop.is_set():
                key = self.reader(0.05)
                if key == "":
                    continue
                with self.ready:
                    if key is None:
                        self.ended = True
                        break
                    self.keys.append(key)
                    self.ready.notify()
        except Exception as error:
            with self.ready:
                self.error = error
        finally:
            with self.ready:
                self.ended = True
                self.ready.notify_all()

    def _wait(self, blocking: bool) -> None:
        # Windows cannot interrupt a wait without a timeout, so wait in short
        # steps to let Python process Ctrl+C.
        while blocking and not self.keys and not self.ended:
            self.ready.wait(0.05)
        if self.error is not None and not self.keys:
            raise self.error

    def read_key(self) -> str | None:
        if self.thread is None:
            return self.reader(None)
        with self.ready:
            self._wait(blocking=True)
            return self.keys.popleft() if self.keys else None

    def read_keys(self, blocking: bool) -> list[str] | None:
        if self.thread is None:
            self.thread = Thread(target=self._collect, name="termcanvas input")
            self.thread.start()
        with self.ready:
            self._wait(blocking)
            if self.ended and not self.keys:
                return None
            keys = list(self.keys)
            self.keys.clear()
            return keys

    def close(self) -> None:
        if self.thread is not None:
            self.stop.set()
            self.thread.join()
