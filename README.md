[![Fjell Lib · Python. Operations for your data model.](https://raw.githubusercontent.com/fjellgrunn/.github/852d51c72c2be6148576036a765d66b113c54f45/art/python-lib.jpg)](https://getfjell.com/lib.html?language=python)

[Field guide](https://getfjell.com/lib.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-lib) · [Connections](https://getfjell.com/architecture.html?language=python#part-lib) · [Playbook](https://github.com/fjellgrunn/python-lib/blob/de490f7139c5bb06c2ad94a1c955e20b31ee093d/docs/playbooks.md) · [For agents](https://getfjell.com/agents.html)

# Fjell lib for Python

> Define the operations an application actually needs. Treat a duplicate create, a missing update and a retry as separate cases.

**Source preview · Python 3.11+ · Apache-2.0**

An in-memory Fjell collection and a domain policy around conditional writes.

A Library wraps a Store. Supply a side-effect-free policy receiving the expected
and proposed full Items. Create has no expected value and removal has no proposed value.
Policy runs before writing. The backing store enforces the snapshot match atomically.
The wrapper only guards writes. Scope reads separately in the application.
MemoryStore implements collection paging in lexical key-token order.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

For a store of ledger entries, use `Library(store, policy)`. Let the policy accept an edit
only if both snapshots exist and their amounts match. The executable example in
[the contract tests](tests/test_contract.py) also exercises create and delete denial.

## Component boundary

- Python distribution `fjell-lib` exposes `fjell_lib`. See the [implementation](src/fjell_lib/__init__.py) and [contract tests](tests).
- Related Fjell dependencies in this language — [types](https://github.com/fjellgrunn/python-types) · [core](https://github.com/fjellgrunn/python-core) · [validation](https://github.com/fjellgrunn/python-validation)
- The [component guide](https://getfjell.com/lib.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-lib)
