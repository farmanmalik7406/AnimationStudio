# Interior Architecture Kit (`2.0m × 2.7m`)

Modular interior room pieces sharing `MAT_WallPaint`, `MAT_WallTile` (mapping `(2.0, 1.2, 1.0)`), and `MAT_TrimWood` (`(1.5, 1.0, 1.0)`) with relative links to `../textures/gameproject/`.

| Asset | File | Dimensions (m) | Rig / Controls | Category |
| --- | --- | --- | --- | --- |
| `SET_Floor_Tile_2m` | `floors/floor_tile_2m.blend` | `2.0 × 2.0 × 0.08` | Static snap slab (`z=[-0.08, 0.0]`) | `Architecture/Floors` |
| `SET_Wall_Plain_2m` | `walls/wall_plain_2m.blend` | `2.0 × 0.14 × 2.7` | Static snap wall | `Architecture/Walls` |
| `SET_Wall_Window_2m` | `windows/wall_window_2m.blend` | `2.0 × 0.14 × 2.7` | `RIG_Wall_Window_2m` (`Sash_Slide_L/R`) + iron grille | `Architecture/Windows` |
| `SET_Wall_Door_2m` | `doors/wall_door_2m.blend` | `2.0 × 0.14 × 2.7` | `RIG_Wall_Door_2m` (`Door_Hinge` `0–110°`, `Bolt_Slide`) | `Architecture/Doors` |
| `SET_Ceiling_Plain_2m` | `ceilings/ceiling_plain_2m.blend` | `2.0 × 2.0 × 0.08` | Static snap slab (`z=[0.0, 0.08]`) | `Architecture/Ceilings` |

Also contains the imported Freeport `4.0m` kit in `freeport_4m/` and earlier game project files in `imported_gameproject/`.
