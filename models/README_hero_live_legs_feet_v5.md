# hero_live_legs_feet_v5.glb: Male Hero live walk & idle, lower legs & feet only

**Approved by Brian** (❤️ reaction, 12:28 PM ET, Dec 27, 2026). Add-only new file; nothing live was changed or overwritten. The engineer switches it over when ready. **NOT TESTED** in the live game (previewed in Godot 4.7.2 only).

- **File:** `models/hero_live_legs_feet_v5.glb`
  - sha256 `7b8a2748bd5118d86be86ea540fcffa2bd67d19a3892dcb9a86d7db26173a460`
- **Clips:** `town_idle` (32 frames, 5.967 s), `unarmed_walk` (33 frames, 1.367 s). Same clip names, bone names, key times and frame counts as live `models/knight_anim_v10b_c_headfix_fix3.glb`.
- **Source:** built from live `knight_anim_v10b_c_headfix_fix3.glb`. Only the rotation tracks of `LeftLeg`, `RightLeg`, `LeftFoot`, `RightFoot`, `LeftToeBase`, `RightToeBase`, `LeftToe_End`, `RightToe_End` changed. Hips, upper legs, spine, neck, head, shoulders, arms, forearms, hands and fingers are identical to live.
- **Result:** soles flat when standing and during planted walk stance; heel-first contact, flat mid-stance, heel lift / toe-off kept in the walk. Loops closed.
- **Known notes:**
  - In the walk, the right toes dip about 2.6 cm below the floor at push-off.
  - Left ankle is only slightly narrowed; fully centring it under the hip would need `LeftUpLeg`, which was left untouched (out of scope).
  - Upper body, including the live elbow pinch, is unchanged on purpose.
- Use by retargeting `town_idle` / `unarmed_walk` from this file in place of the live hero animation source, the same way the live pipeline retargets `knight_anim_v10b_c_headfix_fix3.glb`.
