# Changelog

## 0.1.0 - 2027-01-01

### Added
- Clean, dedicated Blender Animation Studio layout (`assets/`, `shots/`, `scenes/`, `editing/`, `templates/`, `references/`, `scripts/`, `config/`, `renders/`, `exports/`, `cache/`).
- Git LFS tracking rules in `.gitattributes` for `.blend`, 3D interchange, textures, HDRIs, audio, video, and font files.
- Vendored 28 Blender Agent Skills (45 headless tools) from `EL4CTEO/blender-skills` v2.1.4 into `.agents/skills/`.
- Helper scripts: `scripts/verify_skills.py`, `scripts/new_shot.py`, and `scripts/new_asset.py`.
- Studio defaults at `config/studio.json` (24 fps, 1080p, AgX, metric units, naming prefixes).
- Documentation under `docs/` (`STRUCTURE.md`, `GIT_WORKFLOW.md`, `BLENDER_MCP.md`, `SKILLS.md`).
- GitHub Actions CI workflow (`.github/workflows/ci.yml`) validating skills, helper scripts, and JSON config.
