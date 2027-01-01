# Skeleton combat v1: bone_swordsman reaction clips + break pieces (PREVIEW)

Status: preview only. NOT TESTED in game. Nothing pushed. Source `characters_art/monsters/bone_swordsman/bone_swordsman_v2_attacks.glb` untouched.

## bone_swordsman_v3_combat.glb
Same mesh, rig, bone names, node names, skin weights, materials and all 12 existing clips as v2 (original binary chunk is a byte-identical prefix; original nodes/meshes/skins/accessors/animations JSON identical). Adds 5 clips, baked every frame at 30 fps, LINEAR, translation+rotation only. +Y up, meters. Facing: same as v2 (the model faces +Z in glTF, same as the source; not changed).

Tangents: the source mesh has no TANGENT attributes (validator warning MESH_PRIMITIVE_GENERATED_TANGENT_SPACE on the sword). None were added, so the mesh stays exactly as in v2.

Timing is given as fractions of each clip's length, so clips can be time-scaled to 1/APS.

| Clip | Length | Frames (30 fps) | Key moments (fraction) |
|---|---|---|---|
| flinch_light | 0.267 s | 0-8 | 0.00 idle; 0.25 peak recoil (frame 2): head/spine snap back, arms jerk up; upper body only, legs and feet unchanged; 1.00 back to idle |
| stagger | 0.600 s | 0-18 | 0.00 idle; 0.17 recoil back, arms start to fling; 0.33 back (right) foot in the air stepping back; 0.44 back foot lands (contact); 0.61 settled, leaning back, arms out; 1.00 recovered to idle |
| knockdown | 1.400 s | 0-42 | 0.00 idle; 0.19 knees buckle, feet planted; 0.36 tipping backward, feet planted; ~0.50 falling back; 0.67 back hits the ground (contact, uses the existing `death` landing); 0.86 settled; 1.00 lying on back |
| getup | 1.800 s | 0-54 | 0.00 lying on back (same pose as knockdown end); 0.09-0.15 twitch; 0.30 sits up; 0.48 knees drawn in; 0.67 crouch; 0.83 rising; 1.00 idle. Jerky: moves in bursts with short holds |
| death_collapse | 1.033 s | 0-31 | 0.00 idle; 0.16 shudder/sag; 0.35 knees give, feet planted; 0.61 folded down; 0.74 crumpled; 1.00 crumpled heap on the ground, held |

Notes:
- Built by hand-keying on this skeleton's own idle pose (frame 0). The existing `death` clip was used as the base for the knockdown landing and lying pose (lifted 3 cm so it no longer sinks). The Mesh2Motion hit clips were not used: that rig has 27 joints (no fingers) and a different rest pose for the arms, so the mapping is not clean, and they are human reactions.
- The existing `death_crumble` clips pull bones apart and stretch the skin between them (edges up to ~11x rest length), so they were not used for death_collapse. death_collapse keeps the skeleton connected.
- Feet: planted feet are held by leg IK. Lowest point stays at or above about -0.008 m (same as idle) on every frame of all 5 clips.
- getup starts on the exact lying pose where knockdown ends.
- Limits: death_collapse ends as a connected crumpled crouch/heap, not scattered bones (scattered bones are what the break pieces are for). Stagger steps back with the back foot and then steps forward again to return to idle.

## bone_swordsman_break_pieces_v1.glb
12 separate static meshes cut from the same skeleton in its rest pose, split along the mesh's own separate bone islands (no cuts through geometry). Shape unchanged: every source vertex matches a piece vertex within 1.4e-7 m, same 9,824 triangles. Each node's origin is at the piece's vertex centroid (approx. center of mass); mesh vertices are relative to it. Placing every node at its translation reassembles the rest-pose skeleton. Tangents included. No skin, no animation.

| Node | Contents | Node translation (glTF, m) |
|---|---|---|
| skull | skull + jaw (Head) | -0.0003, 1.6138, -0.0055 |
| ribcage_spine | ribs, spine, neck, both clavicles/shoulders | 0.0000, 1.3172, -0.0551 |
| pelvis | pelvis bones + belt + belt tatter | 0.0002, 0.9713, -0.0381 |
| upper_arm_L | left upper arm | 0.2455, 1.3007, -0.0684 |
| lower_arm_L | left forearm + hand | 0.4515, 1.0350, -0.0198 |
| upper_arm_R | right upper arm | -0.2369, 1.3157, -0.0674 |
| lower_arm_R | right forearm + hand | -0.4538, 1.0344, -0.0190 |
| upper_leg_L | left thigh | 0.1159, 0.6943, -0.0408 |
| lower_leg_L | left shin + foot + toes | 0.1472, 0.1287, -0.0358 |
| upper_leg_R | right thigh | -0.1159, 0.6943, -0.0408 |
| lower_leg_R | right shin + foot + toes | -0.1450, 0.1343, -0.0384 |
| weapon | sword (parish_blade), rest-pose position in the right hand | -0.5445, 0.9133, 0.1483 |

L/R are the skeleton's own Left/Right bone names.

Validator (gltf-validator): v3_combat 0 errors, 4 warnings (all present in the v2 source). break_pieces 0 errors, 0 warnings.
