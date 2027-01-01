# Git & Git LFS Workflow

BlenderStudio uses **Git** to track scripts, docs, skills, and project history, and **Git LFS** to store binary Blender/media files without bloating Git history.

## One-Time Setup on a New Machine

1. Install **Git LFS** (already installed if `git lfs version` works):
   ```powershell
   git lfs install
   ```
2. Clone the repo (LFS files download automatically):
   ```powershell
   git clone https://github.com/farmanmalik7406/AnimationStudio.git
   cd AnimationStudio
   ```

## What Is Tracked vs Ignored

| Path / Type | Strategy | Why |
| --- | --- | --- |
| `.agents/skills/`, `docs/`, `scripts/`, `config/` | Standard Git | Small text files; clean diffs |
| `*.blend`, `*.glb`, `*.fbx`, `*.usd*`, `*.abc`, `*.obj`, `*.ply`, `*.spz` | **Git LFS** | Binary 3D files stay fast to clone & pull |
| `*.png`, `*.jpg`, `*.exr`, `*.hdr`, `*.psd`, `*.tga`, `*.tif`, `*.webp` | **Git LFS** | Textures, HDRIs & reference images |
| `*.wav`, `*.flac`, `*.ogg`, `*.mp3`, `*.mp4`, `*.mov`, `*.ttf`, `*.otf` | **Git LFS** | Audio masters, reference video, fonts |
| `renders/`, `exports/`, `cache/`, `shots/**/playblasts/`, `*.blend1` | **Ignored** | Rebuildable outputs & automatic backups |

Full rules live in [`.gitattributes`](../.gitattributes) and [`.gitignore`](../.gitignore).

## Saving & Committing Progress

1. Save your `.blend` with relative paths enabled (`File → External Data → Make Paths Relative`).
2. Check what changed before committing:
   ```powershell
   git status
   ```
3. Commit meaningful milestones rather than every autosave:
   ```powershell
   git add assets/characters/hero_bot/
   git commit -m "feat(hero_bot): finish blocking rig and weight pass"
   git push
   ```
4. Tag major milestones (e.g. locked animatic, final render):
   ```powershell
   git tag -a ep01-anim-lock -m "EP01 animation locked"
   git push origin ep01-anim-lock
   ```

## Branching Tip for `.blend` Files

Binary `.blend` files cannot be auto-merged. Prefer:
- **One person/agent edits a given `.blend` file at a time.**
- Use short-lived feature branches for new assets or shots (`feat/hero-bot-rig`, `shot/ep01-sh010-lighting`).
- Keep lighting, animation, and compositing in separate linked `.blend` files inside each shot folder so work happens in parallel without file conflicts.
- Run `git lfs ls-files` anytime to verify which files are tracked via LFS.
