# Studio Structure & Naming Conventions

BlenderStudio follows a modular asset-and-shot layout inspired by Blender Studio open-movie pipelines.

## Directory Layout

```text
BlenderStudio/
├── .agents/skills/          # 28 vendored Blender Agent Skills (45 headless tools)
├── .github/workflows/       # CI checks (skills, Python scripts, JSON config)
├── assets/                  # Reusable assets linked into shots (source of truth)
│   ├── characters/          # Characters (rig + mesh + shape keys)
│   ├── props/               # Hero and background props
│   ├── sets/                # Environments, terrain & modular kits
│   ├── materials/           # Shared PBR/NPR shader libraries
│   ├── geometry_nodes/      # Reusable Geometry Nodes setups
│   ├── textures/            # Shared tileable maps, decals & HDRIs
│   ├── audio/               # Shared audio organized into vo/, sfx/, music/
│   └── fonts/               # Typography for titles & motion graphics
├── episodes/                # Story, script, shot list & voice manifests per episode
│   └── _template/           # Cloned by scripts/new_episode.py
│       ├── story/           # synopsis.md, script.md, shot_list.json
│       ├── voice/           # dialogue_manifest.json
│       └── refs/            # Storyboard panels & moodboards
├── shots/                   # Per-sequence / per-shot production folders
│   └── _template/           # Template cloned by scripts/new_shot.py
│       ├── anim/            # Animation .blend files
│       ├── comp/            # Compositing .blend files
│       ├── fx/              # FX setups (fx/cache/ is gitignored)
│       ├── lighting/        # Lighting & lookdev overrides
│       └── playblasts/      # Viewport previews (gitignored)
├── scenes/                  # Standalone scenes, tests & sandboxes
│   ├── lookdev/             # Turntables, shader balls, HDRI tests
│   └── staging/             # Layout & blockout scenes
├── editing/                 # VSE timelines, animatics & final edits
│   ├── animatics/
│   └── timelines/
├── templates/               # Startup .blend templates
├── config/
│   └── studio.json          # Studio defaults (24 fps, 1080p, AgX, prefixes)
├── scripts/
│   ├── addons/              # Custom Blender add-ons / extensions
│   ├── automation/          # Batch render, QA & export scripts
│   ├── new_asset.py         # Create a new asset folder under assets/
│   ├── new_shot.py          # Create a new shot folder under shots/
│   └── verify_skills.py     # Validate bundled .agents/skills/
├── references/              # Concept art, storyboards & moodboards
│   ├── concept/
│   └── storyboards/
├── renders/                 # Rendered frames & videos (gitignored)
│   ├── final/
│   ├── playblasts/
│   └── previews/
├── exports/                 # Delivered GLB / FBX / USD packages (gitignored)
├── cache/                   # Sim/bake caches & temp files (gitignored)
└── docs/                    # Structure, Git LFS, MCP & skills docs
```

## Naming Conventions

Use **lowercase `snake_case`** for folder and file names, and **uppercase prefixes** inside Blender datablocks/collections (defined in [`config/studio.json`](../config/studio.json)):

| Category | Prefix | Example Datablock | Example Path |
| --- | --- | --- | --- |
| Character | `CHR_` | `CHR_HeroBot` | `assets/characters/hero_bot/hero_bot.blend` |
| Prop | `PRP_` | `PRP_WoodenChair` | `assets/props/wooden_chair/wooden_chair.blend` |
| Set / Environment | `SET_` | `SET_Workshop` | `assets/sets/workshop/workshop.blend` |
| Material | `MAT_` | `MAT_BrushedSteel` | `assets/materials/brushed_steel.blend` |
| Texture | `TEX_` | `TEX_OakWood_albedo.png` | `assets/textures/oak_wood/` |
| Rig / Armature | `RIG_` | `RIG_HeroBot` | inside `assets/characters/hero_bot/hero_bot.blend` |
| Light | `LGT_` | `LGT_Key` | inside shot `lighting/` file |
| Camera | `CAM_` | `CAM_Main` | inside shot `anim/` file |
| Collection | `COL_` | `COL_Props` | inside `.blend` |

## Scaffolding Helpers

```powershell
# New story / episode
py -3.13 scripts/new_episode.py ep01 --title "First Story" --aspect 16:9

# New reusable asset
py -3.13 scripts/new_asset.py characters hero_bot
py -3.13 scripts/new_asset.py props desk_lamp

# New sequence shot
py -3.13 scripts/new_shot.py ep01 sh010
```

## Linking Over Duplicating

Keep master assets inside `assets/` and **Link + Library Override** them into `shots/` files so updates propagate cleanly without ballooning file sizes or creating conflicting copies.
