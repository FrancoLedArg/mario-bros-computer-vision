import time
from typing import Union

from pynput.keyboard import Controller, Key

_KEY_MAP: dict[str, Union[Key, str]] = {
    "left": Key.left,
    "right": Key.right,
    "up": Key.up,
    "down": Key.down,
    "z": "z",
    "x": "x",
}

_TAP_DURATION_S = 0.05


class KeyboardController:
    def __init__(self) -> None:
        self._controller = Controller()
        self._held: set[str] = set()

    def _resolve(self, key_name: str) -> Union[Key, str]:
        if key_name not in _KEY_MAP:
            raise ValueError(f"Unknown key binding: {key_name!r}")
        return _KEY_MAP[key_name]

    def press(self, key_name: str) -> None:
        if key_name in self._held:
            return
        self._controller.press(self._resolve(key_name))
        self._held.add(key_name)

    def release(self, key_name: str) -> None:
        if key_name not in self._held:
            return
        self._controller.release(self._resolve(key_name))
        self._held.discard(key_name)

    def tap(self, key_name: str) -> None:
        key = self._resolve(key_name)
        self._controller.press(key)
        time.sleep(_TAP_DURATION_S)
        self._controller.release(key)

    def tap_many(self, key_names: frozenset[str]) -> None:
        keys = [self._resolve(name) for name in key_names]
        for key in keys:
            self._controller.press(key)
        time.sleep(_TAP_DURATION_S)
        for key in keys:
            self._controller.release(key)

    def release_all(self, key_names: frozenset[str] | None = None) -> None:
        if key_names is None:
            key_names = frozenset(self._held)
        for key_name in key_names:
            self.release(key_name)
