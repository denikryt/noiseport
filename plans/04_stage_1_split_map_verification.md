# Stage 1 Verification — Inventory and Split Map

## Branch

`stage-1-split-map`

## Commands Run

```bash
git diff --name-status origin/master..upgrade-packages
```

Result: pass. Used as the source list for the split map.

```bash
python - <<'PY'
from pathlib import Path
changed=[]
for line in Path('/tmp/upgrade_files.txt').read_text().splitlines():
    _,path=line.split('\t',1)
    changed.append(path)
text=Path('plans/03_upgrade_packages_split_map.md').read_text()
missing=[p for p in changed if f'`{p}`' not in text]
print('changed files:', len(changed))
print('missing:', len(missing))
if missing:
    print('\n'.join(missing))
    raise SystemExit(1)
PY
```

Result: pass.

```text
changed files: 129
missing: 0
```

```bash
git diff --check
```

Result: pass.

## Product Tests

Not run. Stage 1 changes only planning documents and does not move production code.

## Self-Check

- `plans/03_upgrade_packages_split_map.md` exists.
- Every file from `origin/master..upgrade-packages` is listed in the split map.
- Shared/conflict files are explicitly marked.
- Rejected/out-of-scope files are explicitly marked.
- Later stages have proposed branch-stack relationships.
- No production code is changed in this stage.
