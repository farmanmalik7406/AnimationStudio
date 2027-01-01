# Working Live with Blender MCP

Antigravity connects directly to your open **Blender 5.3** session via the official **Blender Lab MCP** add-on—no Ollama or extra server needed.

## Start a Live Session

1. Open **Blender 5.3** (or install from https://www.blender.org/download/).
2. Enable and start the official **Blender Lab MCP** add-on (https://www.blender.org/lab/mcp-server/).
3. Open `C:\Users\farma\Desktop\BlenderStudio` as your active workspace in Antigravity so all 28 `.agents/skills/` skills load automatically.
4. Start prompting right in chat—for example:
   - *"Inspect the active scene, rename collections to studio conventions, and set 24 fps / 1080p / AgX."*
   - *"Build a three-point lighting setup and turntable camera for `CHR_HeroBot`, then render a preview."*
   - *"Run a QA check on the selected mesh and fix flipped normals."*

## Two Ways to Run Blender Tasks

| Mode | When to use |
| --- | --- |
| **Live Blender MCP** | Interactive modeling, layout, lighting, viewport inspection, and working on unsaved edits in your open Blender window. |
| **Headless Skill Runner** | Reproducible background tasks on saved `.blend` files (QA checks, export verification, loop checks, batch rendering, CI). |

Example headless check (Blender does not need to be open):

```powershell
py -3.13 .agents/skills/blender-core/scripts/run_in_blender.py --blend assets/props/my_prop/my_prop.blend --tool qa_check --require-pass
```

> **Safety reminder:** Never call `bpy.ops.wm.read_factory_settings()` in a live MCP session—it unloads the MCP add-on.
