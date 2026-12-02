# npc_f_casual_a — 03_casual variation A (townswoman) — v2

STATUS: **NOT TESTED in game.** Only checked offline (Blender + numpy LBS clip test).
Add-only successor to v1. v1 files were not overwritten.

## Files
- `npc_f_casual_a_hourglass_a.glb` (1,085,652 B) sha256 `a3f3201a346217d5ab6b87e14bb5951062ca3e74238c590a8c22b03ca7913503`
- `npc_f_casual_a_outfit_hourglass_a.mask.json`: outfit-node hide mask (1777 verts)
- `npc_f_casual_a_shoes_hourglass_a.mask.json`: shoes-node hide mask (1312 foot verts)
- `previews/03_casual_a_v2_sheet.jpg`: sheet ref | front | side | back | walk frame 8 (local only, not in the repo push)
- `_src/`: build scripts and caches (local only)
- `REFERENCE_CREDITS.md`: texture sources and licences

## What changed from v1
- Layered shredded skirt: irregular hem bites, hanging torn strips (mustard and linen), and a fuller lighter underskirt that shows through the slit and the tears. Square patches were removed.
- Chemise neckline frill / gather.
- More hem grime and soot; slightly darker, dirtier mustard and linen.
- Skirt hem was flared and re-weighted toward the hips, then pushed for walk clearance. v1 walk cloth-in at the shin was 18 mm; in v2 the skirt no longer shows up in the cloth-in report (remaining cloth-in is chemise/frill, max 8.1 mm).

## Body / skeleton
- Body: `/workspace/sanctuary_npc/bodies_fit/female_medium_hourglass_a.glb`. The glb contains **no body**, only the garment.
- Skin: the body's own 52 `mixamorig:*` joints, same names, same bind pose (max IBM diff 5.2e-6, max joint TRS diff 4.9e-6). The skeleton was not touched.

## Nodes / masks
| node | parts | tris |
|---|---|---|
| npc_f_casual_a_outfit | chemise 2884, frill 336, vest 2085, laces 224, skirt 3181, mustard strips 108, underskirt 849, linen strips 56, belts+pouch+knife 1116 | 10839 |
| npc_f_casual_a_shoes | leather shoes 980 | 980 |
| **total** | | **11819** (budget 12k) |

Mask indices are into the body glb vertex buffer as three.js loads it.
- Outfit regions: Spine2 480, Hips 257, Spine 244, RightArm 239, LeftArm 234, Spine1 226, LeftUpLeg 32, RightUpLeg 25, ForeArms 20 each.
- Shoe regions: LeftFoot 610, RightFoot 486, RightToeBase 171, LeftToeBase 45 (foot verts enclosed by the shoe below 7.5 cm, eroded one ring).

## Material / textures
- 1 material, alphaMode MASK (cutoff 0.5, frayed hems and slit/tear edges), double-sided, one 1024 atlas.
- Embedded WEBP (q88), `EXT_texture_webp` is **required**: basecolor 1024² (~167 KB), normal 1024² (~59 KB), ORM 1024² (~182 KB).

## Sources / licences
See REFERENCE_CREDITS.md. ambientCG Fabric031, Fabric001, Leather037 — all CC0.

## Clip test (offline; after mask)
| clip | frames | skin-through | cloth-in |
|---|---|---|---|
| Idle | 126 | 0 | 7 verts, 3.2 mm |
| Walking | 32 | 1 vert, 2.6 mm | 5 verts, 8.1 mm (chemise/frill, not the skirt hem) |
| Looking Around | 96 | 3 verts, 2.2 mm | 4 verts, 8.5 mm |

Limb contact (hands/arms brushing the skirt, belts or pouch): max 65 / 40 / 41 cloth verts.
**The zero-clipping goal is NOT fully met**, but the v1 18 mm skirt-into-shin problem in Walk is gone. Remaining pokes are a few millimetres at the arms.

## Known issues (honest)
1. A few chemise/frill verts still sink a few mm at the armpit or neckline (idle 3.2 mm, walk 8.1 mm).
2. Hands pass through the skirt, belts and pouch in some frames (animation contact, no cloth sim). This is accepted for v2.
3. Cloth-vs-cloth (vest vs chemise) was pushed apart at rest but was **not measured in animation**.
4. Some hem holes are a bit large and graphic compared with the painted rags. The hanging strips are simpler than the sheet.
5. The chemise neckline frill is a small gather, not a full period ruffle.
6. The body is bald (the sheet shows an updo). Hair is not part of this outfit.
7. Feet under the shoes were not included in the clip test (the shoe mask hides the enclosed foot).
8. Lighting, alpha edges, LOD and performance are all NOT TESTED in game.
