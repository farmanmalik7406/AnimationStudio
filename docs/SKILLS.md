# Bundled Blender Agent Skills

BlenderStudio vendors **28 skills** and **45 headless tools** from [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) (v2.1.4, MIT License) directly under [`.agents/skills/`](../.agents/skills/).

Because they live in `.agents/skills/`, cloning this repository makes them immediately available to **Antigravity**, **Codex**, **OpenCode**, **Gemini CLI**, **GitHub Copilot**, and **Cursor** with no separate installation.

> Attribution and full MIT license text are in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

## Quick Runner Commands

```powershell
# Validate every SKILL.md and list all 45 headless tools
py -3.13 scripts/verify_skills.py --check-runner

# Show which Blender binary the runner will use
py -3.13 .agents/skills/blender-core/scripts/run_in_blender.py --which

# Inspect a tool's exact JSON argument schema
py -3.13 .agents/skills/blender-core/scripts/run_in_blender.py --tool qa_check -- --help

# Run a check on a saved .blend file
py -3.13 .agents/skills/blender-core/scripts/run_in_blender.py --blend path/to/scene.blend --tool env_report -- --limit 10
```

| Exit code | Meaning |
| --- | --- |
| `0` | Command ran (inspect `pass` in JSON for check tools without `--require-pass`). |
| `1` | Script or Blender failure, or missing result. |
| `2` | Invalid runner request or Blender not found. |
| `3` | `--require-pass` was set and the check returned `pass=false`. |

## Skill Catalog (28 Skills)

| Skill | Description |
| --- | --- |
| `blender-addon-development` | Write or debug a Blender add-on or extension with an operator, panel, bpy.props, preferences or modal tools. Use for registration errors, manifest validation, package builds, bundled wheels and reload tests. |
| `blender-animation` | Animate Blender objects and rigs with keyframes, F-curves, action slots and NLA clips. Retarget Mixamo or BVH mocap, bake a control rig to a game skeleton, extract root motion or check a walk cycle for pops and hitches. |
| `blender-asset-qa` | Inspect a Blender mesh for z-fighting, floating parts, flipped normals, holes, UV defects, skin weights and missing textures. Use to review geometry or produce multi-angle visual checks before delivery. |
| `blender-camera-framing` | Fit a new Blender camera or check shot framing across animation frames. Use for cropped subjects, safe areas, product coverage, copy space, portrait or orthographic layouts, lens shift and near/far clipping. |
| `blender-character-rigging` | Build and fit Blender armatures, Rigify metarigs and game skeletons. Use for IK/FK, skinning, weight painting, deform bones and stress poses when a mesh collapses at the joints. |
| `blender-clothing` | Make Blender clothing follow a character through poses and body morphs. Use for a shirt, pants or layered outfit, transfer skin weights, hide covered faces and check body clipping or poke-through. |
| `blender-compositing` | Finish a Blender render in the compositor. Inspect scene effects, composite a still background plate with alpha, adjust scene-linear exposure and saturation, add bloom, and debug differences between Viewer and final renders. |
| `blender-core` | Run bpy in Blender 5.2 LTS or 5.3 via MCP or headless CLI. Inspect a .blend, find tools, resolve API errors or plan a complete project from blockout or generated mesh to a game-ready character, baked prop with LODs, or finished shot. |
| `blender-environment-kits` | Build Blender terrain from noise or a heightmap, scatter trees and rocks by slope and height, export biome masks, or check modular wall and floor kit pieces against a snap grid. |
| `blender-export-pipelines` | Export assets to Unity, Unreal, Roblox, Godot or the web in FBX, glTF/GLB and USD. Choose axes, clips and scale. Re-import the delivery to compare dimensions, UVs, materials, skin, morph targets and animated vertex positions. Diagnose broken deformation or round-trip losses. |
| `blender-facial-shapekeys` | Set up Blender shape keys and facial rigs. Use for ARKit blendshapes, lip-sync visemes, mirrored expressions, corrective morphs and drivers. Check whether keys actually deform the mesh. |
| `blender-game-optimization` | Reduce triangle count, draw calls and texture memory for Blender game assets. Measure mobile, web, VR or desktop budgets, clean meshes, make LODs, or plan collision proxies and instancing. |
| `blender-gaussian-splats` | Inspect and import 3D Gaussian splat scans from PLY or SPZ in Blender. Check point budgets, opacity, rotation and spherical harmonics, then preview a local crop or create a filtered copy. Native editing needs Blender 5.3. |
| `blender-geometry-nodes` | Build or debug Blender Geometry Nodes tools, procedural modifiers, fields and attributes. Use to inspect sockets, wire a node tree from JSON, instance geometry, or work with repeat and simulation zones. |
| `blender-hair-grooming` | Groom hair, fur or a beard on a Blender surface. Use for scalp masks, guide curves, interpolated children, curl, clumping, strand materials or game hair cards and their texture atlas. |
| `blender-hardsurface-modeling` | Model hard-surface props, furniture, vehicles and mechanical parts in Blender. Choose a bevel, boolean, subdivision and weighted normals stack, tune the silhouette and resolve pinching or shading seams. |
| `blender-lighting-lookdev` | Set up Blender studio lighting, HDRI environments, three-point rigs, product backdrops and looping turntables. Use to judge materials under controlled light or present a finished asset. |
| `blender-pbr-materials` | Build and texture Blender PBR materials. Wire Principled BSDF texture maps, ORM, normal, roughness, transparency and displacement with correct color spaces. Add edge wear, grime, rust or dust. Place a decal or sticker, paint with vertex colors or build trim sheets and tileable surfaces. |
| `blender-pipeline-automation` | Batch convert a folder of FBX, GLB, OBJ, USD or .blend files in headless Blender. Inventory a library, run a skill over multiple files, shard a job or diagnose CLI and CI automation. |
| `blender-rendering` | Render stills, animation frames or previews in Blender Cycles, EEVEE or Workbench. Use for GPU selection, denoising, samples, color management, multi-camera jobs, EXR passes and MP4 output. |
| `blender-retopology-uv` | Retopologize a Blender sculpt or scan, unwrap UVs, pack islands, set texel density in px/m or prepare a lightmap. Choose manual edge flow, Quadriflow, Decimate or planar reduction. |
| `blender-scene-setup` | Organize a Blender scene by units, naming conventions, origins and collections. Audit transforms and missing files, append or link libraries, manage overrides and build asset library catalogs. |
| `blender-sculpting` | Sculpt organic forms and creatures in Blender. Use for multires detail, voxel remesh, dyntopo, masks, face sets and procedural sculpt operations before retopology or high-to-low baking. |
| `blender-simulation` | Simulate Blender cloth draping, rigid body collisions, soft fabric, hair dynamics, fluids or smoke. Use for pinning, colliders, cache baking, Geometry Nodes physics and converting motion to keys. |
| `blender-stylized-npr` | Create anime, cartoon or cel shading in Blender. Use for toon bands, rim lighting, ink outlines, inverted hulls, Line Art, Grease Pencil and stylized rendering for games. |
| `blender-texture-baking` | Bake a normal map, AO, curvature, thickness, ID or PBR texture set in Blender Cycles. Transfer high-poly sculpt detail to a low-poly mesh or flatten a procedural material for export. |
| `blender-video-editing` | Edit rendered shots, footage, music, titles and crossfades into an MP4 or image sequence in Blender's VSE. Track features and solve a camera in a live Clip Editor for a VFX match move. |
| `blender-weather-fx` | Light a Blender sky for dawn, golden hour, sunset or a moonlit night with stars. Set exposure and volumetric fog. Create looping rain, snow, ash or embers, wet surfaces, puddles, ripples, snow cover and storm lightning. |

## Additional Style & Character Specialist Skills (6 Skills)

Vendored from [arjun988/blender-skills](https://github.com/arjun988/blender-skills) (MIT License) for character anatomy, realism, appeal, horror mood, and cinematography:

| Skill | Focus |
| --- | --- |
| `character-artist` | Human anatomy, proportions, facial topology, and deformation edge loops |
| `realistic-style` | Real-world scale, PBR accuracy, skin/micro-detail realism, cinematic lighting |
| `stylized-style` | Appealing stylized proportions, shapes, and lookdev |
| `cartoon-style` | Exaggeration, squash-and-stretch, expressive cartoon appeal |
| `horror-style` | Tension lighting, silhouettes, pacing, and horror reveals |
| `camera-cinematography` | Lens choices, framing, blocking, and dynamic camera movement |

## Updating Vendored Skills

```powershell
git clone --depth 1 https://github.com/EL4CTEO/blender-skills.git .tmp-blender-skills
powershell -ExecutionPolicy Bypass -File .tmp-blender-skills\install\install.ps1 -Agent agents -Project .
Remove-Item -Recurse -Force .tmp-blender-skills
py -3.13 scripts/verify_skills.py --check-runner
```

Review `git diff .agents/skills`, update `THIRD_PARTY_NOTICES.md`, and commit the update.
