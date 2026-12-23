"""A small domain boundary around Fjell stores."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from threading import RLock

from fjell_core import Conflict, Duplicate, Store
from fjell_types import Item, Key, check
from fjell_validation import same_identity, validate_page, validate_result


class MemoryStore:
    def __init__(self, items: Iterable[Item] = ()):
        self._lock = RLock()
        self._items: dict[Key, Item] = {}
        for item in items:
            self.create(item)

    def get(self, key: Key) -> Item | None:
        with self._lock:
            return self._items.get(key)

    def children(
        self, kt: str, parent: Key | None, *, limit: int = 50, offset: int = 0
    ) -> list[Item]:
        validate_page(kt, limit, offset)
        with self._lock:
            keys = [k for k in self._items if k.kt == kt and k.parent() == parent]
            return [
                self._items[k] for k in sorted(keys, key=Key.token)[offset : offset + limit]
            ]

    def create(self, item: Item) -> None:
        with self._lock:
            if item.key in self._items:
                raise Duplicate
            self._items[item.key] = item

    def replace(self, expected: Item, replacement: Item) -> None:
        same_identity(expected, replacement)
        with self._lock:
            if self.get(expected.key) != expected:
                raise Conflict
            self._items[expected.key] = replacement

    def remove(self, expected: Item) -> None:
        with self._lock:
            if self.get(expected.key) != expected:
                raise Conflict
            del self._items[expected.key]


class Library:
    """Policy is called on proposed changes, never on an unguarded reread."""

    def __init__(self, store: Store, policy: Callable[[Item | None, Item | None], bool]):
        self._store, self._policy = store, policy

    def get(self, key: Key) -> Item | None:
        item = self._store.get(key)
        validate_result(key, item)
        return item

    def _guard(self, before: Item | None, after: Item | None) -> None:
        check(self._policy(before, after) is True, "write rejected by policy")

    def create(self, item: Item) -> None:
        self._guard(None, item)
        self._store.create(item)

    def replace(self, expected: Item, replacement: Item) -> None:
        same_identity(expected, replacement)
        self._guard(expected, replacement)
        self._store.replace(expected, replacement)

    def remove(self, expected: Item) -> None:
        self._guard(expected, None)
        self._store.remove(expected)
