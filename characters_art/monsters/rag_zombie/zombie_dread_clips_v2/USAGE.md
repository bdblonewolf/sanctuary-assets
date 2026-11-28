# zombie_dread_clips v2 (fixes feet + backward knees)  — NOT TESTED in game (offline checks only), NOT pushed
File: zombie_dread_clips.glb  (skeleton-only GLB, 54 bones, same skeleton/hierarchy/rest/IBM as live rag_zombie.glb)
Source skeleton: characters_art/monsters/rag_zombie/rag_zombie.glb  sha256 e0d4790991f334cd618e9f9b84e0043bdb37c8f2395c948de5da9011e63e7939
Clips (30 fps, no root motion, hips translation track only):
- zombie_prone_idle  91 frames / 3.00 s  (loop; last frame closes onto frame 0, delta 0.0)
- zombie_rise        48 frames / 1.567 s (play once; frame 0 == prone_idle frame 0; last frame == live walk frame 0, delta 0.0 deg / 0 m)
Use as v1: load clips onto the zombie, play prone_idle looped, play rise once, then cross over to walk (no blend needed; poses match).
v1 (zombie_dread_clips/) is untouched. v2 rise is 1.567 s / 48 frames (v1: 1.400 s / 43 frames) because foot swings were spread out; use the duration from the file.
## Changes vs v1
- Knees: pure hinge, forward-only. Min knee flexion (rel. rest) prone_idle 32/40 deg, rise 26.8 deg; 0 hyperextension frames (v1: 91 idle frames, 22 rise frames, down to -139 deg).
- Ankle/toe in range (ankle -30..50, toe -20..90 deg): 0 violations (v1 up to 48.7 deg out).
- Feet: planted foot flat heel-down, toes tucked while kneeling/pushing up (burpee photo reference). Max single-frame foot turn local 23.1 deg / world 29.5 deg (v1 82.7 / 61.9).
- Head, spine, arms keep the jerky feel; arms NOT clamped (visual check only).
## Known limits
- Last ~8 frames of rise blend into live walk f0; that pose has its own knee/foot twist residual (up to 16 deg knee, 13 deg ankle) and a -0.039 m toe sink. Idle min y +0.0001 m; rise min y -0.0391 only in the blend tail (= live walk f0).
Previews: previews/zombie_rise_strip.png, zombie_prone_idle_strip.png, zombie_rise_feet_knees_closeup.png, ref_human_prone_to_stand.png (CC BY-SA 4.0 credit in REFERENCE_CREDITS.txt).
