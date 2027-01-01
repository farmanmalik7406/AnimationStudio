# BlenderStudio Modular Asset Catalog

Master index of reusable, real-world-scale, QA-verified Blender 5.3 assets. Add `assets/` in **Blender → Edit → Preferences → File Paths → Asset Libraries** to browse every approved asset via `blender_assets.cats.txt`.

## Grid & Rig Standards

| Domain | Snap Grid | Height / Width Standard | Rigging Rule |
| --- | --- | --- | --- |
| **Architecture (Interiors)** | `2.0m × 2.0m` | `2.7m` ceiling height, `0.14m` wall thickness | Doors/windows use hinged/sliding pivot bones + open/close limit constraints |
| **City (Exteriors)** | `4.0m × 4.0m` | `3.0m` floor height | Streetlights expose `light_on` / `intensity` custom properties; gates hinge cleanly |
| **Roads** | `8.0m` module | `7.0m` two-lane asphalt + `0.5m` curbs/sidewalks | Flat `z = 0.0` road deck, curbs raised `+0.15m`, snap origins at tile center |
| **Nature / Trees** | Free (`z = 0.0`) | Real-world heights (`4–12m` trees) | Trunk/branch wind-sway armature + exposed `wind_strength` property |
| **Props** | Free (`z = 0.0`) | Real-world metric scale | Interactive parts (lids, drawers, handles) rigged on named pivot bones |

**Every asset must have:** applied scale `(1, 1, 1)`, bottom-aligned origin (`z = 0`), clean UVs, `Principled BSDF` (`AgX`) PBR materials, passed `qa_check`, Asset Browser metadata + UUID, and its own `README.md`.

---

## Asset Registry

### Architecture
| Asset | File | Dimensions (m) | Rig / Controls | QA | Status |
| --- | --- | --- | --- | --- | --- |
| `SET_Floor_Tile_2m` | `assets/architecture/floors/floor_tile_2m.blend` | `2.0 × 2.0 × 0.08` | Static (snap tile) | Pending | Building |
| `SET_Wall_Plain_2m` | `assets/architecture/walls/wall_plain_2m.blend` | `2.0 × 0.14 × 2.7` | Static (snap wall) | Pending | Building |
| `SET_Wall_Window_2m` | `assets/architecture/windows/wall_window_2m.blend` | `2.0 × 0.14 × 2.7` | `RIG_Wall_Window_2m` (`Sash_Slide_L/R`) + iron grille | Pass | Built & Verified |
| `SET_Wall_Door_2m` | `assets/architecture/doors/wall_door_2m.blend` | `2.0 × 0.14 × 2.7` | `RIG_Wall_Door_2m` (`Door_Hinge` `LOCAL Y` `0–110°` + `Bolt_Slide`) | Pass | Built & Verified |
| `SET_Ceiling_Plain_2m` | `assets/architecture/ceilings/ceiling_plain_2m.blend` | `2.0 × 2.0 × 0.08` | Static (snap slab w/ underside trim) | Pass | Built & Verified |

### Architecture (Freeport 4m Modular Kit)
Imported from `E:\BlenderProjects\NewProject\NewProject.blend` (`04_ARCHITECTURE`). Original `4.0m` grid (`4.0m` wall height, `0.3m` wall thickness) preserved intact alongside `2m` interior modules. All textures link relatively to `assets/textures/freeport/` (`0` missing).

| Asset Kit | File | Count | Rig / Controls | QA | Status |
| --- | --- | ---: | --- | --- | --- |
| `Freeport Architecture 4m` (`ARC_*`) | `assets/architecture/freeport_4m/freeport_architecture_4m.blend` | 48 | Static modular kit (`16,540` tris, scale `1,1,1`) | Partial (pivot check pending for `-0.2m` floor slabs) | Imported & Tagged |

### Props & Weapons (Freeport Kit)
| Asset Kit | File | Count | Asset Browser Category | Status |
| --- | --- | ---: | --- | --- |
| `Freeport Barriers & Cover` (`PROP_Barrier_*`) | `assets/props/freeport/freeport_barriers_cover.blend` | 8 | `Props/Freeport/Barriers` | Imported & Tagged |
| `Freeport Containers & Crates` (`PROP_Container_*`, `Crate`, `Barrel`, `Pallet`, `Case`, `Tank`) | `assets/props/freeport/freeport_containers_crates.blend` | 12 | `Props/Freeport/Containers` | Imported & Tagged |
| `Freeport Furniture` (`PROP_Furn_*`) | `assets/props/freeport/freeport_furniture.blend` | 12 | `Props/Freeport/Furniture` | Imported & Tagged |
| `Freeport Industrial` (`PROP_Ind_*`) | `assets/props/freeport/freeport_industrial.blend` | 12 | `Props/Freeport/Industrial` | Imported & Tagged |
| `Freeport Weapons` (`WPN_Rifle_Freeport`, `WPN_Rifle_Toon`) | `assets/props/freeport/freeport_weapons.blend` | 2 | `Props/Freeport/Weapons` | Imported & Tagged |

### Characters (Freeport Rigged Kit)
All 5 rigs share the 28-bone **`CHR_Operator_Skeleton`**, centered at `(0, 0, 0)`, with the full character Collection marked as an Asset (`Characters/Freeport`).

| Character | File | Collection | Preserved Actions | Status |
| --- | --- | --- | --- | --- |
| Base Body | `assets/characters/freeport/base_body.blend` | `CHR_Freeport_BaseBody` | *(none)* | Imported & Tagged |
| Security A | `assets/characters/freeport/security_a.blend` | `CHR_Freeport_SecurityA` | `ANIM_Tactical_SecurityA`, `TEST_Pose_Extreme`, `TRL_ACT_SecurityA` | Imported & Tagged |
| Security B | `assets/characters/freeport/security_b.blend` | `CHR_Freeport_SecurityB` | `ANIM_Walk_InPlace` | Imported & Tagged |
| Raider A | `assets/characters/freeport/raider_a.blend` | `CHR_Freeport_RaiderA` | `ANIM_Tactical_RaiderA`, `TRL_ACT_RaiderA` | Imported & Tagged |
| Raider B | `assets/characters/freeport/raider_b.blend` | `CHR_Freeport_RaiderB` | `ANIM_Tactical_RaiderB`, `TRL_ACT_RaiderB` | Imported & Tagged |

### Sets, Materials & Textures (Freeport)
| Library | File / Folder | Count | Asset Browser Category | Status |
| --- | --- | ---: | --- | --- |
| `SET_Freeport_Dock04` | `assets/sets/freeport_dock04/freeport_dock04.blend` | 261 objs (`TRL_Map_Dock04` + Lighting + FX) | `Sets/Freeport` | Imported & Tagged |
| `Freeport Materials` | `assets/materials/freeport_materials.blend` | 33 (`26` PBR + `3` FX + `4` Title/Haze) | `Materials/Freeport` | Imported & Tagged |
| `Freeport Textures` | `assets/textures/freeport/` | 105 PNGs (`21.96 MB`, `512×512`) | — (referenced relatively) | Copied |

### Roads
| Asset | File | Dimensions (m) | Rig / Controls | QA | Status |
| --- | --- | --- | --- | --- | --- |
| `RD_Straight_8m` | `assets/roads/segments/road_straight_8m.blend` | `8.0 × 8.0 × 0.23` (`z=[-0.08, 0.15]`) | Static snap tile (lane markings + curbs) | Pass | Built & Verified |
| `RD_Corner_8m` | `assets/roads/segments/road_corner_8m.blend` | `8.0 × 8.0 × 0.23` (`z=[-0.08, 0.15]`) | Static snap tile (tangent curved markings) | Pass | Built & Verified |
| `RD_TJunction_8m` | `assets/roads/segments/road_tjunction_8m.blend` | `8.0 × 8.0 × 0.23` (`z=[-0.08, 0.15]`) | Static snap tile (stop bar + dashes) | Pass | Built & Verified |
| `RD_Crossroad_8m` | `assets/roads/segments/road_crossroad_8m.blend` | `8.0 × 8.0 × 0.23` (`z=[-0.08, 0.15]`) | Static snap tile (4-way zebra crosswalks) | Pass | Built & Verified |

### City
| Asset | File | Dimensions (m) | Rig / Controls | QA | Status |
| --- | --- | --- | --- | --- | --- |
| `CTY_StreetLight_01` | `assets/city/street_props/street_light_01.blend` | `0.44 × 2.05 × 6.58` | `light_on` / `intensity` / `flicker` + driven spot & lens | Pass | Built & Verified |
| `CTY_Building_Shop_4m` | `assets/city/buildings/building_shop_4m.blend` | `4.14 × 4.64 × 6.73` | `RIG_Shop_Shutter` (`Z` slide `0–2.10m`) + `sign_on` | Pass | Built & Verified |
| `CTY_ElectricPole_01` | `assets/city/street_props/electric_pole_01.blend` | `2.20 × 0.75 × 8.00` | 5 named `ANCHOR_Cable_*` empties + transformer | Pass | Built & Verified |
| `CTY_CompoundWall_4m` | `assets/city/buildings/compound_wall_4m.blend` | `4.0 × 0.44 × 2.10` | Static wall + `CTY_CompoundWall_Gate_4m` (`RIG_CompoundGate` `±110°`) | Pass | Built & Verified |
| `CTY_Building_House_8m` | `assets/city/buildings/building_house_8m.blend` | `8.0 × 7.6 × 8.44` | `lights_on` custom prop driving warm interior windows | Pass | Built & Verified |
| `CTY_Building_Apartment_12m` | `assets/city/buildings/building_apartment_12m.blend` | `12.0 × 9.0 × 14.66` | `lights_on` custom prop (stairwell + apt windows) | Pass | Built & Verified |
| `CTY_Building_CornerShop_8m` | `assets/city/buildings/building_corner_shop_8m.blend` | `8.0 × 8.0 × 7.13` | `sign_on` + `lights_on` custom props (dual lit signs) | Pass | Built & Verified |
| `CTY_Building_Warehouse_12m` | `assets/city/buildings/building_warehouse_12m.blend` | `12.0 × 10.0 × 7.65` | Industrial dock w/ steel roller bays & skylights | Pass | Built & Verified |

### Sets (Assembled Environments)
| Set | File | Contents | Asset Browser Category | Status |
| --- | --- | --- | --- | --- |
| `SET_City_StreetBlock_01` | `assets/sets/city_street_block_01/city_street_block_01.blend` | `163` objs (`8m` avenue + T-junction, 7 buildings, compound wall, 6 streetlights, 6 electric poles w/ sagging cables, trees/bushes, Freeport props, dusk lighting) | `Sets/City` | Built & Verified |
| `SET_Interior_Flat_2m` | `assets/sets/interior_flat_2m/interior_flat_2m.blend` | `88` objs (`6×4m` 2-room flat: Bedroom + Living/Study, removable front wall & ceiling collections, rigged doors/windows, 10 Freeport furniture props, practical + dusk lighting) | `Sets/Interiors` | Built & Verified |

### Nature & Trees
| Asset | File | Dimensions (m) | Rig / Controls | QA | Status |
| --- | --- | --- | --- | --- | --- |
| `NAT_Tree_Neem_01` | `assets/nature/trees/tree_neem_01.blend` | `6.87 × 5.78 × 8.04` | `RIG_Tree_Neem_01` + `wind_strength` driver (`0.25`) | Pass | Built & Verified |
| `NAT_Tree_Palm_01` | `assets/nature/trees/tree_palm_01.blend` | `4.92 × 5.03 × 8.31` | `RIG_Tree_Palm_01` + `wind_strength` driver (`0.35`) | Pass | Built & Verified |
| `NAT_Bush_01` | `assets/nature/foliage/bush_01.blend` | `1.59 × 1.35 × 1.04` | `RIG_Bush_01` + `wind_strength` driver (`0.20`) | Pass | Built & Verified |
