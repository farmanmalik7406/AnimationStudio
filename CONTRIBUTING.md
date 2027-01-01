# Contributing

1. Ensure Git LFS is installed (`git lfs install`).
2. Follow the folder layout and naming prefixes in [docs/STRUCTURE.md](docs/STRUCTURE.md).
3. Save `.blend` files with relative paths (`File → External Data → Make Paths Relative`).
4. Never commit heavy outputs inside `renders/`, `exports/`, `cache/`, or `*.blend1` backups.
5. Before pushing:
   ```powershell
   py -3.13 scripts/verify_skills.py --check-runner
   py -3.13 -m py_compile scripts/verify_skills.py scripts/new_shot.py scripts/new_asset.py
   ```
6. Update vendored skills following [docs/SKILLS.md](docs/SKILLS.md#updating-vendored-skills) and keep [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) accurate.
