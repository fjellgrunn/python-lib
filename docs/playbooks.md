# Fjell lib for Python playbooks

## Change the component

1. Allow category edits and refuse amount changes on a posted entry. Try both with the same key.
2. Simulate a concurrent edit after the caller reads the entry. Even a permitted edit must fail against a stale snapshot.
3. Try an identity change, a duplicate create and a stale delete. Check the original owner and winner after each failure.
4. List entries under two different accounts using the same statement number. Test page boundaries and empty scopes.

## Verify in isolation

Use a clean checkout with Python 3.11+ and Git. The following commands exercise this package.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_lib --cov-branch
python -m build
```

## Check downstream compatibility

Pin the new commit in a disposable checkout of the [Python integration repository](https://github.com/fjellgrunn/python).
Update each intervening dependent in order so all callers use one copy of each typed contract.
Re-run the account and storage exercises and compare the output with the
[shared fixture](https://github.com/fjellgrunn/graph-api/blob/main/fixtures/items.json).
Read the [cross-language playbook](https://getfjell.com/agents.html#exchange) before
changing identity, wire data or ordering. Preserve the last known working references
until downstream verification finishes. Restore those references if it fails.
