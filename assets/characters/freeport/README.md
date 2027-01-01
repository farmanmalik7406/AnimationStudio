# Freeport Characters

Imported from `E:\BlenderProjects\NewProject\NewProject.blend` (`01_CHARACTERS`).

All 5 rigs share the 28-bone **`CHR_Operator_Skeleton`** armature, are centered at world `(0, 0, 0)`, and have their full character Collection marked as an Asset Browser asset (`Characters/Freeport`) for clean **Link + Library Override** workflows.

| File | Collection | Objects | Preserved Actions |
| --- | --- | ---: | --- |
| `base_body.blend` | `CHR_Freeport_BaseBody` | 2 | *(none)* |
| `security_a.blend` | `CHR_Freeport_SecurityA` | 9 | `ANIM_Tactical_SecurityA`, `TEST_Pose_Extreme`, `TRL_ACT_SecurityA` |
| `security_b.blend` | `CHR_Freeport_SecurityB` | 8 | `ANIM_Walk_InPlace` |
| `raider_a.blend` | `CHR_Freeport_RaiderA` | 8 | `ANIM_Tactical_RaiderA`, `TRL_ACT_RaiderA` |
| `raider_b.blend` | `CHR_Freeport_RaiderB` | 8 | `ANIM_Tactical_RaiderB`, `TRL_ACT_RaiderB` |

All textures resolve via relative paths to `../../textures/freeport/`.
