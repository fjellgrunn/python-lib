from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from fjell_core import Conflict, Duplicate
from fjell_types import Invalid, Key, loads

from fjell_lib import Library, MemoryStore

ITEMS = loads((Path(__file__).parent.parent / "fixtures/items.json").read_text())
ENTRY = ITEMS[2]


def test_lifecycle():
    store = MemoryStore()
    lib = Library(store, lambda before, after: True)
    lib.create(ENTRY)
    edit = ENTRY.with_fields(category="maps")
    with pytest.raises(Duplicate):
        lib.create(edit)
    with pytest.raises(Invalid):
        lib.replace(ENTRY, ITEMS[3])
    lib.replace(ENTRY, edit)
    with pytest.raises(Conflict):
        lib.replace(ENTRY, ENTRY)
    with pytest.raises(Conflict):
        lib.remove(ENTRY)
    assert lib.get(ENTRY.key) == edit
    lib.remove(edit)
    assert lib.get(ENTRY.key) is None


def test_policy():
    def fixed(old, new):
        return (
            old is not None
            and new is not None
            and old.to_dict()["amountMinor"] == new.to_dict()["amountMinor"]
        )

    lib = Library(MemoryStore(ITEMS), fixed)
    with pytest.raises(Invalid):
        lib.replace(ENTRY, ENTRY.with_fields(amountMinor=0))
    with pytest.raises(Invalid):
        lib.remove(ENTRY)
    with pytest.raises(Invalid):
        lib.create(ENTRY)
    assert lib.get(ENTRY.key) == ENTRY
    edit = ENTRY.with_fields(category="reference")
    lib.replace(ENTRY, edit)
    assert lib.get(ENTRY.key) == edit


def test_collection():
    store = MemoryStore(reversed(ITEMS))
    assert store.children("account", None) == ITEMS[:1]
    assert store.children("entry", ITEMS[1].key, limit=1, offset=1) == ITEMS[3:4]
    assert store.children("entry", Key("account", "acct-8").child("statement", "2026-11")) == []
    with pytest.raises(Invalid):
        store.children("entry", None, limit=0)


def test_concurrent_replace():
    store = MemoryStore([ENTRY])

    def attempt(n):
        item = ENTRY.with_fields(revision=n)
        try:
            store.replace(ENTRY, item)
        except Conflict:
            return None
        return item

    with ThreadPoolExecutor(4) as pool:
        winners = [x for x in pool.map(attempt, range(8)) if x is not None]
    assert winners == [store.get(ENTRY.key)]
