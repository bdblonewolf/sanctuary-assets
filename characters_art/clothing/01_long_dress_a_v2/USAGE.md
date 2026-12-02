# npc_f_longdress_a — 01_long_dress variation A — v2

STATUS: **NOT TESTED in game.** Only checked offline (Blender + numpy LBS clip test).
Add-only successor to v1. v1 files were not overwritten.

## Files
- `npc_f_longdress_a_hourglass_a.glb` (900,076 B) sha256 `707560ccdb2110e54a3f06d0d22bb1adcdb8203115c33567445bea15fa15f9f2`
- `npc_f_longdress_a_dress_hourglass_a.mask.json`: dress-node hide mask (2171 verts)
- `npc_f_longdress_a_hood_hourglass_a.mask.json`: hood-node hide mask (459 verts)
- `previews/01_long_dress_a_v2_sheet.jpg`: sheet ref | front | side | back | walk frame 8 (local only, not in the repo push)
- `_src/`: build scripts, cfg/tex json, parts, .blend, PNG masters, clip log (local only)
- `REFERENCE_CREDITS.md`: texture sources and licences

## What changed from v1
- Deeper oxblood / wine (blacks kept deep). Procedural damask/brocade on the dress and hood, worn gold embroidered band just above the muddy hem, tighter 13-eyelet criss-cross lacing, less regular weave, more hem grime.
- Hood face opening is no longer turned inward (that was clipping the jaw). Extra jaw clearance. Idle and Walk hood cloth-in is now 0; Looking Around is still about 13 mm.
- Armpit: more torso-side offset and a little Arm-to-Shoulder/Spine2 weight on the crease only (not the sleeve). Idle skin-through dropped from 9 verts / 4.3 mm to 1 vert / 1.0 mm; Looking Around skin-through dropped from 28 verts / 13.2 mm to 4 verts / 4.8 mm.

## Body / skeleton
- Body: `/workspace/sanctuary_npc/bodies_fit/female_medium_hourglass_a.glb`. The glb contains **no body**, only the garment.
- Skin: the body's own 52 `mixamorig:*` joints, same names, same bind pose (max IBM diff 5.2e-6, max joint TRS diff 4.9e-6). The skeleton was not re-rigged or edited.

## Nodes / masks
| node | parts | tris |
|---|---|---|
| npc_f_longdress_a_dress | bodice 3228, skirt 3600, belt+tail+buckle+pouch 688, front laces 384 | 7900 |
| npc_f_longdress_a_hood | hood 1776 | 1776 |
| **total** | | **9676** (budget 12k) |

Mask indices are into the body glb vertex buffer as three.js loads it.
- dress regions: Spine2 506, LeftArm 282, RightArm 270, Hips 250, Spine 244, Spine1 236, ForeArms 162 each, LeftUpLeg 35, RightUpLeg 24
- hood regions: Head 170, Spine2 144, RightArm 54, LeftArm 51, Neck 40. The opening is a little wider than v1, so more of the (bald) scalp shows.

## Material / textures
- 1 material, alphaMode MASK (cutoff 0.5, frayed hems), double-sided, one 1024 atlas.
- Embedded WEBP (q88), `EXT_texture_webp` is **required**: basecolor 1024² (~36 KB), normal 1024² (~186 KB), ORM 1024² (~237 KB).

## Sources / licences
See REFERENCE_CREDITS.md. ambientCG Fabric032, Fabric001, Leather037 — all CC0.

## Clip test (offline; after mask)
| clip | frames | skin-through | cloth-in |
|---|---|---|---|
| Idle | 126 | 1 vert, 1.0 mm | 14 verts, 10.6 mm |
| Walking | 32 | 5 verts, 17.8 mm | 7 verts, 14.8 mm |
| Looking Around | 96 | 4 verts, 4.8 mm | 30 verts, 12.6 mm |

Limb contact (hands/arms brushing the skirt or pouch) is counted separately: max 39 / 20 / 21 cloth verts.
**The zero-clipping goal is NOT met**, but underarm and hood-on-idle/walk are clearly better than v1.

## Known issues (honest)
1. A little underarm crease clipping remains when the arms come down (RightArm/Spine2), up to 17.8 mm on a few verts in Walk.
2. Hood vs jaw/neck still clips about 13 mm during Looking Around (14 cloth verts, hood-only). Idle and Walk hood are clean.
3. Hands pass through the skirt and pouch in some frames (animation contact, no cloth sim). This is accepted for v2.
4. The damask is a procedural diamond/ogee, not a painted floral brocade, so it is simpler than the sheet. The gold hem is a worn band, not stitched thread.
5. The body is bald. The hood opening shows more scalp than v1; hair has to be hidden or swapped for hood-friendly hair.
6. Toes peek under the hem in walk (by design).
7. Lighting, alpha edges, LOD and performance are all NOT TESTED in game.
