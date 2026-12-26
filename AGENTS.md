# Catoptrum Archipelago — Agent Guide

Public Archipelago 0.6.x multiworld integration for **Catoptrum**: APWorld Python package, PopTracker auto-tracker pack, starter player YAML template, and friend quick-start guide.

## Layout

- `catoptrum/`: Archipelago world implementation (`__init__.py`, options, locations, items, rules, data package) and `catoptrum/tests/test_world_contract.py`.
- `scripts/build_apworld.py`: Builds deterministic `dist/catoptrum.apworld` zipimport archive.
- `poptracker/`: PopTracker pack for Chapter Keys & Trials tracking.
- `Catoptrum_Friend_Template.yaml` and `FRIEND_GUIDE.md`: Player YAML template and setup documentation.
- `.github/workflows/ci.yml`: Contract test and `zipimport` build verification on Python 3.12.

## Local Verification

```bash
python3 -m unittest catoptrum/tests/test_world_contract.py -v
python3 scripts/build_apworld.py
python3 -c "import sys; sys.path.insert(0, 'dist/catoptrum.apworld'); import catoptrum; d = catoptrum.load_data_package(); b = catoptrum.evaluate_pool(catoptrum.default_option_values(), d); assert b.valid, b"
```

- Do not commit `dist/` build artifacts.
- Scan branch commits before pushing: `gitleaks git --no-banner --log-opts="origin/main..HEAD" .`

## Public Repository Standards

1. Keep `Catoptrum_Friend_Template.yaml` synchronized with the canonical option schema whenever options change.
2. Keep documentation and commit messages public-appropriate: never commit credentials, private internal endpoints, or personal data.
3. Pin GitHub Actions to exact 40-character commit SHAs with least-privilege `contents: read` permissions.
