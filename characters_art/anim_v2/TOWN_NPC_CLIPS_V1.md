# town_npc_clips_v1 - TownNpc work / cook / male sit-family clips (PUSHED add-only to sanctuary-assets characters_art/anim_v2/)

**NOT TESTED IN GODOT.** Built and checked only with numpy FK, Blender 4.2.3 renders and pygltflib checks on the art box.
Pushed add-only to sanctuary-assets `characters_art/anim_v2/` after Brian's approval (GLBs unchanged from the staged copies). Not yet in sanctuary-godot or sg_dng from this handoff.
Asked for by the Game Engineer (ask-c236di). All three files are add-only, new names, drop-in packs in the same format as `clips_female_medium_hourglass_a_fem_sit_v1.glb` (SIT_PACK_F).

## Files (this folder)
| file | for | size | clips |
|---|---|---|---|
| `clips_female_medium_hourglass_a_town_v2.glb` | all 7 female TownNpcs (retargeted from hourglass_a exactly like SIT_PACK_F) | 1371352 B | the 11 existing SIT_PACK_F clips (data bit-identical) + **work**, **cook** |
| `clips_male_regular_town_v1.glb` | Orrin, Wynn (`male_regular.glb`, 1.78 m) | 1259156 B | idle, walk, walk_natural, talk (identical to anim_v2) + **re-keyed** sit, sit_talk, sleep, sit_down, stand_up, sit_to_sleep, sleep_to_sit + **work** |
| `clips_male_brute_muscular_town_v1.glb` | Bram (`male_brute_muscular.glb`, 1.98 m mesh, scaled to 1.88) | 1265852 B | same list |

All three: 52-bone mixamorig skeleton, node rest TRS identical to the source pack (checked), rotation track on every joint + Hips translation, LINEAR, no scale tracks, quaternions unit length, no NaN.
Previews: `previews/female_work_cook_preview.jpg`, `previews/male_sit_sleep_work_preview.jpg` (plus `male_transitions_preview.jpg`, `female_dress_closeup_work_cook.jpg`, `male_sit_closeup.jpg`). Full numbers: `validation.json`. Rebuild scripts: `tools/` (paths inside point at /workspace on the art box).

## Clip tables (from validation.json)
### clips_female_medium_hourglass_a_town_v2.glb
| clip | dur (s) | keys | loop | seam (deg / hips m) | foot vs floor (cm) | status vs source pack |
|---|---|---|---|---|---|---|
| idle | 5.967 | 180 | LOOP | 0.0 / 2e-05 | -0.01 .. 0.01 | identical to source |
| walk | 1.257 | 39 | LOOP | 0.0 / 0.00192 | -0.28 .. 0.75 | identical to source |
| walk_natural | 1.033 | 32 | LOOP | 0.0 / 0.00192 | -0.33 .. 0.39 | identical to source |
| talk | 10.067 | 303 | LOOP | 0.0 / 0.0 | -0.01 .. 0.01 | identical to source |
| sit | 5.0 | 151 | LOOP | 0.0 / 0.0 | -0.0 .. 0.0 | identical to source |
| sit_talk | 5.0 | 151 | LOOP | 0.0 / 0.0 | -0.0 .. 0.0 | identical to source |
| sleep | 5.0 | 151 | LOOP | 0.0 / 0.0 | -0.0 .. 0.0 | identical to source |
| sit_down | 1.0 | 31 | one-shot | one-shot | -0.0 .. 0.0 | identical to source |
| stand_up | 1.1 | 34 | one-shot | one-shot | -0.0 .. 0.0 | identical to source |
| sit_to_sleep | 1.4 | 43 | one-shot | one-shot | -0.0 .. 0.0 | identical to source |
| sleep_to_sit | 1.0 | 31 | one-shot | one-shot | 0.0 .. 0.0 | identical to source |
| work | 4.0 | 121 | LOOP | 0.0 / 0.0 | -0.0 .. -0.0 | NEW |
| cook | 4.0 | 121 | LOOP | 0.0 / 0.0 | -0.0 .. -0.0 | NEW |

### clips_male_regular_town_v1.glb
| clip | dur (s) | keys | loop | seam (deg / hips m) | foot vs floor (cm) | status vs source pack |
|---|---|---|---|---|---|---|
| idle | 5.967 | 180 | LOOP | 0.0 / 2e-05 | -0.01 .. 0.01 | identical to source |
| walk | 1.438 | 44 | LOOP | 0.0 / 0.00071 | -0.54 .. 0.69 | identical to source |
| walk_natural | 1.033 | 32 | LOOP | 0.0 / 0.00071 | -0.58 .. 0.96 | identical to source |
| talk | 10.067 | 303 | LOOP | 0.0 / 1e-05 | -0.01 .. 0.01 | identical to source |
| sit | 5.0 | 151 | LOOP | 0.0 / 0.0 | -0.0 .. -0.0 | re-keyed (new) |
| sit_talk | 5.0 | 151 | LOOP | 0.0 / 0.0 | -0.0 .. -0.0 | re-keyed (new) |
| sleep | 5.0 | 151 | LOOP | 0.0 / 0.0 | -0.0 .. -0.0 | re-keyed (new) |
| sit_down | 1.0 | 31 | one-shot | one-shot | -0.0 .. 0.0 | re-keyed (new) |
| stand_up | 1.1 | 34 | one-shot | one-shot | -0.0 .. 0.0 | re-keyed (new) |
| sit_to_sleep | 1.4 | 43 | one-shot | one-shot | -0.0 .. 0.03 | re-keyed (new) |
| sleep_to_sit | 1.0 | 31 | one-shot | one-shot | 0.0 .. 0.03 | re-keyed (new) |
| work | 4.0 | 121 | LOOP | 0.0 / 0.0 | 0.0 .. 0.0 | NEW |

### clips_male_brute_muscular_town_v1.glb
| clip | dur (s) | keys | loop | seam (deg / hips m) | foot vs floor (cm) | status vs source pack |
|---|---|---|---|---|---|---|
| idle | 5.967 | 180 | LOOP | 0.0 / 3e-05 | -0.02 .. 0.01 | identical to source |
| walk | 1.688 | 52 | LOOP | 0.0 / 0.00154 | -0.67 .. 0.83 | identical to source |
| walk_natural | 1.033 | 32 | LOOP | 0.0 / 0.00154 | -0.53 .. 0.78 | identical to source |
| talk | 10.067 | 303 | LOOP | 0.0 / 1e-05 | -0.01 .. 0.01 | identical to source |
| sit | 5.0 | 151 | LOOP | 0.0 / 0.0 | -0.0 .. 0.0 | re-keyed (new) |
| sit_talk | 5.0 | 151 | LOOP | 0.0 / 0.0 | -0.0 .. 0.0 | re-keyed (new) |
| sleep | 5.0 | 151 | LOOP | 0.0 / 0.0 | -0.0 .. 0.0 | re-keyed (new) |
| sit_down | 1.0 | 31 | one-shot | one-shot | -0.0 .. 0.0 | re-keyed (new) |
| stand_up | 1.1 | 34 | one-shot | one-shot | -0.0 .. 0.0 | re-keyed (new) |
| sit_to_sleep | 1.4 | 43 | one-shot | one-shot | -0.0 .. 0.03 | re-keyed (new) |
| sleep_to_sit | 1.0 | 31 | one-shot | one-shot | -0.0 .. 0.03 | re-keyed (new) |
| work | 4.0 | 121 | LOOP | 0.0 / 0.0 | -0.0 .. -0.0 | NEW |

Loop flags: the GLB has no loop flag. Loop clips are idle, walk, walk_natural, talk, sit, sit_talk, sleep, **work**, **cook** (first key == last key, 0.0 deg). One-shots: sit_down, stand_up, sit_to_sleep, sleep_to_sit. This matches town_npc.gd, which sets LOOP_LINEAR on sit/sit_talk/sleep, and `_play_pose` forces LOOP_LINEAR on any non-transition clip.

## Female `work` and `cook` (new, authored)
- Source: none existed for these (see audit below), so they are keyed from the female idle standing pose with numpy FK + 2-bone arm IK. Skeleton, rest pose and mesh untouched. Feet are IK-planted (0.0 cm drift), hips y constant 0.905 m.
- Both 4.0 s, 121 keys at 30 fps, seamless (seam 0.0 deg, first key == last key).
- `work`: standing at a counter or table, torso leaned about 20 deg, head looking down, both hands on the surface kneading or sorting. Alternating push and pull strokes, two per loop. Hands y [0.913, 0.925] m, z [0.23, 0.3] m ahead of the root, palms down.
- `cook`: standing at a pot, right hand stirring a slow circle (radius 5 cm, 2 circles per loop, centre x = -0.045 m, z = 0.30 m, y = [0.975, 0.995] m), left hand resting at the pot edge (x +0.15, y [0.922, 0.928], z 0.27 m), small torso sway (yaw 3 deg).
- Placement: root on the floor with the counter or pot front edge about 0.25 m ahead of it (counter top about 0.90 to 0.92 m, pot rim about 0.92 m). Face the counter. A counter lower than about 0.85 m or higher than 1.0 m would make the hands float or sink.
- Scale: hands are at about 0.545 x body height. Shorter or taller bodies keep the same joint angles, so the table contact height scales with them (Ayla 1.42 m: top about 0.77 m; Ness 1.73 m: about 0.94 m).
- Arm reach is within the arm length (needed 0.45 m, arm 0.464 m), so wrists stay in line with the forearm, no twisting.
- Checked on bare `female_medium_hourglass_a` and on `npc_f_longdress_a_hourglass_a.glb` (standing skirt follows the legs, no arm, skirt or belt-pouch clipping seen in side, 3/4 and front close-ups).

## Male clips
### sit family (re-keyed, upright masculine sit)
Source: `anim_v2/clips_male_regular.glb` and `clips_male_brute_muscular.glb`. They already had sit, sit_talk, sleep, sit_down, stand_up, sit_to_sleep, sleep_to_sit. These were Wolcen's lounge pose (knees about 0.79 m apart, hands behind the head), so they were re-keyed the way fem_sit_v1 did it for the female: numpy edit of a copy, no re-rig.
- Pose: pelvis and spine upright, head level, knees 30.0 cm apart (centre to centre), ankles 33.0 cm apart, feet flat, toes out 8 deg, hands resting on the thighs.
- Same placement as SIT_PACK_F: root at floor level at the seat centre, thigh underside [0.449, 0.45] m (0.45 m bench), feet at floor (foot vs floor 0.0 cm). Hips z 0.032 m (regular, nudged 3 cm forward so the shins clear the 0.30 m bench front edge) and 0.003 m (brute). Knees about 0.472 m ahead (regular) and 0.547 m ahead (brute), ankles 0.303 / 0.32 m ahead.
- `sit_down` starts standing 0.328 m ahead of the root (same constant as the female, so `STAND_UP_SHIFT` 0.328 and `keep_xz` in town_npc.gd work unchanged). `stand_up` ends there. Foot slide is a few cm, as in the original.
- `sit_down`, `stand_up`, `sit_to_sleep`, `sleep_to_sit` are rebuilt from the new sit pose with the original anim_v2 transition code, then the legs are blended onto the sit pose at the join and the hips are lifted so the feet never sink below the floor. End of each transition vs the first key of the next clip (max joint angle, deg): {'sit_down_end_vs_sit0': 0.0, 'stand_up_start_vs_sit0': 0.0, 'sit_to_sleep_end_vs_sleep0': 0.09, 'sleep_to_sit_end_vs_sit0': 0.0}.
- `sleep` is a seated doze (head droops), NOT lying down, same as SIT_PACK_F and as the Wolcen and Quill clips. npc_life.gd has no bed-lie logic (a bed is only a seat prop), so a horizontal sleep would need an engineer change. This was not built.

### male `work` (new, authored)
- Wolcen's `work_hammer` was checked first and rejected: retargeted onto the male bodies, the right wrist snaps 108 deg in one frame and the hand goes limp at the strike, which breaks the natural-wrist rule. It is untouched in `wolcen_dequant.glb`.
- Authored instead: bench work, torso leaned forward, right hand strokes along the bench (planing, sawing or rubbing, 2 strokes per 4.0 s, 9 cm travel), left hand steadies the work, palms down, head looking at the hands. 121 keys, seamless, feet planted (drift 0.0 cm).
- Bench top: regular about 1.03 m, brute about 1.13 m (about 0.575 x body height). Right hand y [1.02, 1.03] m, z [0.255, 0.345] m (regular); y [1.12, 1.13] m, z [0.265, 0.355] m (brute). Root about 0.25 m behind the bench front edge. Arms reach 0.52 of 0.538 m (regular) and 0.59 of 0.609 m (brute), so the arms are nearly straight. A bench much lower than that makes the hands float.

## Audit: what already existed
- `town_npc.gd` (sg_dng, mtime Dec 19 21:13): female packs load `SIT_CLIPS_F` from SIT_PACK_F; male `pack:"male"` loads only ss_idle/ss_walk/ss_run from `anim_variant_male_hands9.glb` (no skin, Node3D joints, no sit/sleep/work) and `talk` from `anim_variant_male.glb`. sit, sleep and work are then `_idle_alias` copies (tagged `idle_fallback`, so npc_life ignores them).
- Orrin and Wynn use `male_regular.glb`, Bram `male_brute_muscular.glb`; Ysara, Ilyra, Mira, Ness, Ayla, Bel, Rohesia use `pack:"female"`.
- Existing clips with these names: Wolcen `work_hammer` (rejected, above), Quill `work_write` (seated writing), anim_v2 per-body sit families (reused, re-keyed for males), `m2m_human_anims_mixamo.glb` (221 Mesh2Motion clips incl. hammering, farm, pickup_table; retargeted candidates looked off-balance, not used). No cook or stir clip exists anywhere (searched sanctuary-assets, sanctuary_art, free_packs, m2m_test, the live bundle, KayKit, UAL1/UAL2 by clip name).

## Integration notes for the Game Engineer (NOT done, nothing modified)
1. Female: swap SIT_PACK_F to the v2 file and add "work", "cook" to SIT_CLIPS_F (loop LINEAR). The `pack == SIT_PACK_F` rest-from-source-skeleton branch in `_retarget_clip` must match the new path.
2. Male: town_npc.gd only loads a sit pack when `pack_key == "female"`. Add a male branch (pick the pack by body: male_regular vs male_brute_muscular) loading sit, sit_down, stand_up, sit_talk, sleep, sit_to_sleep, sleep_to_sit, work (loop sit, sit_talk, sleep, work; one-shot the rest). Do not load idle/walk from these packs, keep hands9 for those. Extend the `pack == SIT_PACK_F` check in `_retarget_clip` to the male packs: they are skinned Skeleton3D sources like SIT_PACK_F.
3. `cook`: npc_life.gd `clip_state` maps pose labor and cook both to "work". To use the real cook clip: `elif pose == "cook" and _real_clip(ap, ["cook"]) != "": want = "cook"`. Add "cook" to the `slow` blend list in `_play_pose`.
4. `_retarget_clip` zeroes hips x/z for any clip that is not sit, sleep or stand. work and cook sway at most 1.2 cm, harmless; planted feet may slide about 1 cm.
5. `martsirt_loader.gd` around line 1213 also aliases sit/sleep/work to idle when a clip is missing (separate code path).
6. TownNpc rescales the model to d.height (Bram 1.88 / 1.98 = 0.95). The 0.45 m bench therefore scales with the NPC (Bram seat about 0.43 m, Ness about 0.47 m). Same as the existing female behaviour.
7. Ayla uses her own skeleton `ayla_phimn_body_v3kskel`. Not tested with these clips.
