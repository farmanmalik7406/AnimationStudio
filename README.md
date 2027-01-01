# BlenderStudio

A clean, reusable **Blender 5.3 animation studio** managed with **Git + Git LFS**, ready for live **Blender MCP** sessions in Antigravity and bundled with **28 Blender Agent Skills** (45 headless tools).

Clone once—get the full studio folder layout, Git LFS rules, scaffold scripts, docs, and all Blender skills ready to use.

## Quick Start

```powershell
git lfs install
git clone https://github.com/farmanmalik7406/AnimationStudio.git
cd AnimationStudio

# Verify bundled skills & Blender 5.3 runner
py -3.13 scripts/verify_skills.py --check-runner
py -3.13 .agents/skills/blender-core/scripts/run_in_blender.py --which
```

## Documentation

- [Studio Structure & Naming](docs/STRUCTURE.md) — directory layout, prefixes, and linking workflow
- [Git & Git LFS Workflow](docs/GIT_WORKFLOW.md) — tracking `.blend` progress, tags, branching, and ignores
- [Blender MCP Guide](docs/BLENDER_MCP.md) — connecting Antigravity live to Blender 5.3
- [Bundled Blender Skills](docs/SKILLS.md) — all 28 skills, 45 headless tools, and update steps
- [Contributing](CONTRIBUTING.md) & [Third-Party Notices](THIRD_PARTY_NOTICES.md)

## Common Commands

```powershell
# Scaffold a new episode (story, script, shot_list.json, dialogue_manifest.json)
py -3.13 scripts/new_episode.py ep01 --title "First Story" --aspect 16:9

# Scaffold a new reusable asset (characters | props | sets | materials | geometry_nodes)
py -3.13 scripts/new_asset.py characters hero_bot

# Scaffold a new shot from shots/_template/
py -3.13 scripts/new_shot.py ep01 sh010

# Check which files are tracked via Git LFS
git lfs ls-files
```

## Directory Overview

```text
.agents/skills/   28 vendored Blender Agent Skills (45 headless tools, MIT)
.github/          CI validation (skills, helper scripts, JSON config)
assets/           Reusable studio library (characters, props, sets, materials, GN, textures, audio/vo|sfx|music, fonts)
episodes/         Per-episode story, script, shot list & voice manifests (+ _template/)
shots/            Per-sequence shot folders + _template/
scenes/           Lookdev, staging & sandbox .blend files
editing/          VSE timelines & animatics
templates/        Startup .blend templates
config/           studio.json (24 fps, 1080p, AgX, naming prefixes)
scripts/          add-ons, automation, new_asset.py, new_shot.py, verify_skills.py
references/       Concept art & storyboards
renders/          Final renders, playblasts & previews (gitignored)
exports/          GLB / FBX / USD deliveries (gitignored)
cache/            Sim/bake caches (gitignored)
docs/             Structure, Git LFS, MCP & skills documentation
```

## License

MIT License — see [LICENSE](LICENSE). Bundled third-party skills are also MIT licensed — see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
