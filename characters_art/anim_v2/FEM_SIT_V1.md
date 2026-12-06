# fem_sit_v1: feminine seated clips for female_medium_hourglass_a

`clips_female_medium_hourglass_a_fem_sit_v1.glb` is a drop-in replacement for `clips_female_medium_hourglass_a.glb`.
The original file is unchanged. Use the same way (README.md in this folder): the body is `characters_art/bodies/female_medium_hourglass_a.glb`, the clips file has no mesh.

## What changed
Same 11 clip names, same key times and frame counts, same 52-bone mixamorig skeleton and rest pose (checked: node TRS identical).
- `idle`, `walk`, `walk_natural`, `talk`: copied unchanged (output data identical to the original).
- Re-keyed: `sit` (5.0 s, 151 keys, loop), `sit_talk` (5.0 s, 151, loop), `sleep` (5.0 s, 151, loop), `sit_down` (1.0 s, 31), `stand_up` (1.1 s, 34), `sit_to_sleep` (1.4 s, 43), `sleep_to_sit` (1.0 s, 31).
- Pose: pelvis and spine upright (the old pose leaned back about 21 deg and twisted about 11 deg), head level, knees about 20 cm apart (old about 53 cm), feet flat and about 22 cm apart, shins near vertical, toes turned out 6 deg, hands flat on the thighs with fingers toward the knees (old: one hand at the lap crease, one on the hip).
- Edited by keying bones of a copy of the original clips (numpy FK/IK, no re-rig, no mesh change). The original per-frame motion of spine, neck and head is kept, so sleep still droops her head and sit_talk still nods.
- The edit fades in by hip height, so the standing ends of `sit_down` and `stand_up` are the original standing pose.

## Placement (unchanged from the original clips)
- Root at floor level. Hips are about 1 cm behind the root. Thigh underside is at 0.446 m (UpLeg joint 0.519 m).
- Bench front edge about 0.30 m ahead of the root (+Z). Knees are about 0.37 m ahead and ankles about 0.32 m ahead of the root.
- `sit_down` starts standing 0.328 m ahead of the root; `stand_up` ends there. Move the root forward 0.328 m when it finishes.

## Checks (Blender 4.2.3 evaluated mesh, body female_medium_hourglass_a)
- Loop seam: sit, sit_talk and sleep first and last keys are identical (0.0 deg).
- Feet: lowest vertex -0.12 cm to -0.15 cm in every clip (old: -0.14), including mid-transition.
- Thigh against thigh: 0 cm intersection in all seated frames. Shins are outside a 0.45 m box with its front edge 0.30 m ahead. Heels are about 2 cm into a solid box's front-bottom, which a real bench with a gap would not touch.
- Glute and upper-thigh flesh goes up to about 4.6 cm below the seat plane (old pose: 5.5 cm, with the shin also inside the box). Soft-tissue sink, same as the original rule.
- End of each transition vs the first key of the clip it leads into: at most 2.2 deg (old file: 19 deg at the foot).

## Known issues
- NOT TESTED in Godot or three.js.
- Hands rest about 1 cm above the thigh skin by design. Fingers keep the original finger curl. There is no numeric hand-through-thigh test (a mesh test was unreliable); this was judged on close-up renders from front, side, top and 3/4.
- With `characters_art/clothing/01_long_dress_a_v2/npc_f_longdress_a_hourglass_a.glb` the skirt does not follow the sit well. It is skinned for standing, so the front panel hangs down between the knees, the thighs and knees come out of the skirt, and the back of the skirt goes into the bench and below the floor in the transitions. Roughly 410 skirt vertices are inside a 0.45 m box (old pose: 520). The old clip had the same problem. The dress was not changed; fixing it needs a seated skirt variant (add-only).
- sit_talk is nearly the same as sit because the source sit_talk has only about 2 cm of hand motion.
- Reproduce with `fem_sit_v1_tools/` (paths inside point at /workspace on the art box).
