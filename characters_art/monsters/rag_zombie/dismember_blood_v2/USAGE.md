# Dread v5 blood v2 — preview assets

NOT TESTED in-game. Add-only. Do not switch live paths until Brian approves. v1 files are unchanged.

Stumps and severed parts are cut from the live hyper-realistic `rag_zombie_dread_v5.glb` (54-bone skeleton, clips idle/walk/attack/hit/death). The old `rag_zombie` dismember meshes are not used. Blood textures, flipbooks and pools are body-independent.

## Files
- `rag_zombie_dread_v5_dismember_blood_v2.glb` — dread v5 split into hideable skinned parts, plus stump and severed-side caps.
- `rag_zombie_dread_v5_severed_v2.glb` — static bind-pose severed pieces, each with its gory cap.
- Cap atlas: `rag_zombie_blood_cap_atlas_v2_bc.png`, `_n.png`, `_orm.png`. Optional living atlas: `rag_zombie_blood_cap_atlas_living_v2_bc.png`.
- Pools: `rag_zombie_blood_pool_{a,b,c}_v2_bc/n/orm.png`, growth `rag_zombie_blood_pool_growth_v2.png`.
- Smears: `rag_zombie_blood_smear_{a,b}_v2_bc/n/orm.png`.
- Drag trails: `rag_zombie_blood_drag_{a,b}_v2_bc/n/orm.png`.
- Skin overlay: `rag_zombie_blood_skin_splatter_v2_bc/n/orm.png`. Separate decal. Do not repaint the base skin.
- `rag_zombie_blood_decals_v2.glb` — pools a/b/c, smears, drag trails and the skin splatter as separate nodes. Show one ground decal per instance.
- Flipbooks, 1024×1024, 4×4 cells of 256, left to right, top to bottom, straight alpha:
  - `rag_zombie_blood_spray_flipbook_v2.png` — heavier arterial spurt, about 30–32 fps, once at the cut.
  - `rag_zombie_blood_hit_splatter_flipbook_v2.png` — heavy-hit splatter, about 24–30 fps.
  - `rag_zombie_blood_trail_drip_flipbook_v2.png` — drip trail for a falling limb, about 16–20 fps.
  - `rag_zombie_blood_drip_flipbook_v2.png` — stump drip, about 16 fps.
- `rag_zombie_blood_drip_ground_v2_bc.png` — landed drip mark, about 0.15–0.25 m.

## Node names
Node names match the current gore set, so the existing sever logic can find them. The file names use `rag_zombie_dread_v5_`, but the nodes stay `rag_zombie_*`.

| Cut | Hide on body | Stump cap | Stump bone | Severed piece | Severed bone |
|---|---|---|---|---|---|
| head | `rag_zombie_head` | `rag_zombie_cap_head` | mixamorig:Spine2 | `rag_zombie_sev_head` | mixamorig:Neck |
| arm_l | `rag_zombie_arm_l` | `rag_zombie_cap_arm_l` | mixamorig:LeftShoulder | `rag_zombie_sev_arm_l` | mixamorig:LeftArm |
| arm_r | `rag_zombie_arm_r` | `rag_zombie_cap_arm_r` | mixamorig:RightShoulder | `rag_zombie_sev_arm_r` | mixamorig:RightArm |
| leg_l | `rag_zombie_leg_l` | `rag_zombie_cap_leg_l` | mixamorig:Hips | `rag_zombie_sev_leg_l` | mixamorig:LeftUpLeg |
| leg_r | `rag_zombie_leg_r` | `rag_zombie_cap_leg_r` | mixamorig:Hips | `rag_zombie_sev_leg_r` | mixamorig:RightUpLeg |
| waist | `rag_zombie_lower_body` plus both legs | `rag_zombie_cap_waist` | mixamorig:Spine | `rag_zombie_sev_legs` | mixamorig:Hips |

`rag_zombie_upper_torso` stays on the body for every cut except it is the remaining upper body after a waist cut.

Severed-side caps are also in the dismember file, skinned, named `rag_zombie_sevcap_head`, `rag_zombie_sevcap_arm_l`, `rag_zombie_sevcap_arm_r`, `rag_zombie_sevcap_leg_l`, `rag_zombie_sevcap_leg_r`, `rag_zombie_sevcap_waist`. Hide those on the body. The matching cap is already inside each severed piece.

Parts were separated by skin weights. Body vertex positions are the dread v5 positions; the mesh was not stretched. The 54-bone skin and the five clips are kept. Cap geometry is new and is skinned rigidly to the bone in the table.

## Cuts on dread v5
- head: neck loop, centre about (0.000, 1.529, 0.028)
- arm_l: shoulder loop, centre about (0.162, 1.429, 0.014)
- arm_r: shoulder loop, centre about (-0.163, 1.426, 0.017)
- waist: loop between upper torso and lower body, centre about (-0.004, 1.107, 0.025)
- leg_l: thigh loop, centre about (0.071, 0.941, -0.002)
- leg_r: thigh loop, centre about (-0.067, 0.938, -0.002)

The dread legs are separate mesh shells from the torso. Leg cloth weighted to each leg stays with that leg. Loincloth weighted to the hips stays with `rag_zombie_lower_body`.

## Caps
Undead caps are dark red, with torn rim flaps, sinew strands, layered flesh, a jagged bone end and drips. Gaps around the bone are closed by the cap. The detached arm cut is the cap itself, not covered by a sleeve.

## Blood
Pools are near-black red, darker in the centre, with soaked edges. ORM: R = AO, G = roughness, B = metallic. Normals are OpenGL (+Y). Metallic 0, specular about 0.22, no emission. Use standard alpha blending.

Growth mask: R, G, B are pools a, b, c. Same reveal as v1: `alpha = base.a * clamp((growth - mask) / 0.06, 0, 1)`.

Skeletons, the Hollow King, ghosts/Shades and Ash Wraiths stay bloodless.

## Source
Cut from `rag_zombie_dread_v5.glb`. Blood remixed from existing Sanctuary gore and decal textures. Nothing downloaded. No push.
