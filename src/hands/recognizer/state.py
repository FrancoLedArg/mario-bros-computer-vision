from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class GestureState:
    primary: str
    modifiers: frozenset[str] = frozenset()
    debug: dict[str, Any] = field(default_factory=dict)
