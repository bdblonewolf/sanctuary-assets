# hair_modular_v2 (Sanctuary) - NOT TESTED IN GODOT

Modular skinned hair for the bald bodies. v2 = new front hairline + layered bangs, neutral grayscale textures that tint to 8 natural hair colours, and all NPC / hero bodies. v1 (`characters_art/hair/modular_v1/`, if pushed) is untouched. Each GLB: the target body's exact 52-bone `mixamorig:*` skeleton and rest pose, one skinned mesh `<style>_hair` with a hair-card surface (`hair_<style>`, MASK 0.3, double sided) and a scalp-cap surface (`hair_<style>_cap`, MASK 0.5). No animations, no body. File name `<style>__<body>.glb`.

## Styles (6) x bodies (14) = 42 GLBs
| style | gender | what |
|---|---|---|
| m_wavy | male | mid-length wavy with layered fringe (warrior hair refit) |
| m_slick | male | slicked back, short tail stubs, tail plank removed as in v1 (new cap hairline plus a few temple wisps, no full bangs by design) |
| m_crop | male | short crop, tapered stubble hairline, cap only (no cards) |
| f_bob | female | wavy bob with side-swept wisps |
| f_long_a | female | long straight, layered side-swept bangs + face-framing strands (Bel locks refit) |
| f_long_b | female | long straight, same bangs, different strand layout (Ysara locks refit) |

Bodies: male = male_regular, male_brute_muscular, player_warrior, player_necromancer. Female = female_medium_hourglass_a, player_archer, player_elementalist, ysara_body, ilyra_body, mira_body, ness_body, ayla_body, bel_body, rohesia_body. Use the file whose <body> matches the body the NPC/hero actually loads (the fit is per body).

## What changed vs v1 (bangs / front hairline)
- v1 problem: a hard straight 'bandeau' slab of cards ended at the forehead, and a hard scalp-cap edge with a dark scalp strip showed in front of and under the cards.
- v2: the source cards over the forehead are cut away (front faces removed), and 13-31 new tapered (wavy 23, bob 17, slick 13, long 31), cambered bang cards per file are ray-cast onto each head (asymmetric side sweep, uneven lengths, strand-broken tips, textured from the same atlas, windows chosen to match the average luminance).
- Scalp cap: hairline built per gender in head-local azimuth/elevation (soft temple recession, small left/right asymmetry, low-frequency wander), cap triangles subdivided 2x with a curvature-following midpoint so the fade is smooth, fade width is measured in millimetres from the hairline (same width at forehead and temples), feathered strand tongues in the alpha, root-matched colour (cap = card colour x0.78 linear), tucked behind the bangs.

## 8-colour tint system
Textures are neutral grayscale (mean linear 0.72). Set the material colour to the tint and the texture does the strand detail. Values are in `hair_palette.json` (sRGB hex, sRGB 0-1, linear). In Godot `albedo_color` = sRGB value (the glTF importer does the same from baseColorFactor); each GLB ships with its style's default tint in baseColorFactor so it looks right with no code.

| colour | target strand colour | cards albedo_color (sRGB) | cap albedo_color (sRGB) | cards linear |
|---|---|---|---|---|
| blonde | #C4A874 | #E3C387 | #CBAE78 | [0.76668, 0.54385, 0.24257] |
| dark_blonde | #8F7249 | #A68556 | #94764C | [0.3815, 0.23371, 0.09254] |
| brown | #5B412C | #6A4D35 | #5F442E | [0.1453, 0.07342, 0.03498] |
| dark_brown | #2E2018 | #37271E | #302219 | [0.03795, 0.02006, 0.01269] |
| black | #0E0C0C | #121010 | #0F0D0D | [0.0061, 0.00511, 0.00511] |
| red | #7B2A1B | #8F3221 | #802C1C | [0.2751, 0.03216, 0.01522] |
| strawberry_red | #AE6248 | #CA7255 | #B4664B | [0.58787, 0.16964, 0.09] |
| grey_silver | #8E8E94 | #A5A5AC | #939399 | [0.37569, 0.37569, 0.4113] |

Godot (not run):

    var pal = JSON.parse_string(FileAccess.get_file_as_string("res://assets/sa/characters_art/hair/modular_v2/hair_palette.json"))["colours"]
    func tint_hair(mi: MeshInstance3D, colour: String) -> void:
        var p = pal[colour]
        for s in mi.mesh.get_surface_count():
            var m := (mi.mesh.surface_get_material(s) as StandardMaterial3D).duplicate()
            var is_cap := m.resource_name.ends_with("_cap")
            m.albedo_color = Color.html(p["cap_albedo" if is_cap else "cards_albedo"]["srgb_hex"])
            mi.set_surface_override_material(s, m)

black is #0E0C0C target (linear albedo ~0.005), deep black; grey_silver tops out at #8E8E94 so it does not blow out.

## NPC / hero coverage (`npc_assignments.json`, random style + colour, seed 20261219)
Bald bodies (just add the hair GLB to `extra`): Orrin, Bram, Wynn (coast), hero bodies player_warrior / player_necromancer / player_archer / player_elementalist.
Baked-in hair (hide the baked mesh AND add the new GLB): Ysara (`ysara_locks` in npc_ysara_body_hair.glb), Ilyra (`ilyra_locks` in masters/npc_ilyra_body_hair_v2.glb), Mira (`mira_locks`), Ness (`ness_locks`).
Separate hair piece in `extra` (replace the entry): Ayla (`pieces/npc_f_ayla_hair_v3kskel.glb`), Bel (`npc_bel_hair_v3kskel.glb`), Rohesia (`npc_rohesia_hair_v3kskel.glb`).
Not covered: Wolchen and Quill (bespoke single GLBs with hair baked in), Holt, Myrine, Laya, Orithya, Sable (no glb in wild_npcs.json); name the body they use and they get added.

| NPC | body file | style | colour | current hair | action |
|---|---|---|---|---|---|
| Orrin | male_regular | m_slick | dark_blonde | bald body (male_regular.glb) | add hair GLB to extra |
| Bram | male_brute_muscular | m_crop | blonde | bald body (male_brute_muscular.glb) | add hair GLB to extra |
| Wynn | male_regular | m_crop | dark_brown | bald body (coast_npcs.json, male_regular.glb) | add hair GLB to extra |
| Ysara | ysara_body | f_bob | brown | BAKED: body glb npc_ysara_body_hair.glb contains mesh ysara_locks | hide mesh ysara_locks, add hair GLB to extra |
| Ilyra | ilyra_body | f_long_a | grey_silver | BAKED: masters/npc_ilyra_body_hair_v2.glb contains mesh ilyra_locks | hide mesh ilyra_locks, add hair GLB to extra |
| Mira | mira_body | f_long_b | black | BAKED: npc_mira_body_hair.glb contains mesh mira_locks | hide mesh mira_locks, add hair GLB to extra |
| Ness | ness_body | f_bob | strawberry_red | BAKED: npc_ness_body_hair.glb contains mesh ness_locks | hide mesh ness_locks, add hair GLB to extra |
| Ayla | ayla_body | f_long_a | red | separate hair piece in extra: pieces/npc_f_ayla_hair_v3kskel.glb (body has no hair) | REPLACE that extra entry with the new hair GLB |
| Bel | bel_body | f_long_a | brown | separate hair piece in extra: npc_bel_hair_v3kskel.glb (body has no hair) | REPLACE that extra entry with the new hair GLB |
| Rohesia | rohesia_body | f_bob | dark_blonde | separate hair piece in extra: npc_rohesia_hair_v3kskel.glb (body has no hair) | REPLACE that extra entry with the new hair GLB |

| hero body | default style | default colour |
|---|---|---|
| player_warrior | m_slick | grey_silver |
| player_necromancer | m_crop | dark_brown |
| player_archer | f_long_a | strawberry_red |
| player_elementalist | f_long_a | black |

Wiring is as in v1: `scripts/world/town_npc.gd:44-59` re-parents every skinned mesh of each `extra` GLB under the body Skeleton3D; the skip-regex at 277/362/462 matches 'hair' so mesh/material names are safe. `hero.gd:588 _build_body` still needs a hair step (re-parent the same way, hide with helm like the web p1Hair). I changed nothing in sanctuary_godot or monsters_3d.json.

## Clipping validation (my own Python skinning, vertex-inside-body by winding number, all 42 GLBs)
Poses: rest, head yaw 45 L/R, pitch down 30, look up 25, roll 20, spine bow 30, plus extreme yaw 70 L/R. Result: 0 hair-card vertices and 0 cap vertices inside the body in every pose in every file (0.0 mm). Method: rest clearance 2.5 mm, pose-aware push-out bake (8 passes), then any card triangle that still touches a vertex inside the body in any pose (bang roots on brows, hair resting on shoulder geometry) is removed (counts in the table). Limits: vertex test only (a long thin card edge can still graze between vertices), own LBS in Python, Blender 4.2.3 renders. Card skinning unchanged from the sources; not re-weighted. Textures: 1024 WebP (EXT_texture_webp) atlases, 512 WebP cap; MASK not BLEND.

| file | KB | tris | verts inside (cards, worst pose) | worst depth mm | verts inside (cap) | faces culled |
|---|---|---|---|---|---|---|
| f_bob__ayla_body.glb | 1248 | 18871 | 0 | 0.0 | 0 | 10 |
| f_bob__bel_body.glb | 1060 | 14139 | 0 | 0.0 | 0 | 4 |
| f_bob__female_medium_hourglass_a.glb | 1061 | 14134 | 0 | 0.0 | 0 | 4 |
| f_bob__ilyra_body.glb | 1084 | 14697 | 0 | 0.0 | 0 | 4 |
| f_bob__mira_body.glb | 1053 | 13916 | 0 | 0.0 | 0 | 0 |
| f_bob__ness_body.glb | 1035 | 13465 | 0 | 0.0 | 0 | 0 |
| f_bob__player_archer.glb | 1019 | 13150 | 0 | 0.0 | 0 | 0 |
| f_bob__player_elementalist.glb | 1030 | 13444 | 0 | 0.0 | 0 | 0 |
| f_bob__rohesia_body.glb | 1060 | 14114 | 0 | 0.0 | 0 | 8 |
| f_bob__ysara_body.glb | 1065 | 14222 | 0 | 0.0 | 0 | 0 |
| f_long_a__ayla_body.glb | 2573 | 31200 | 0 | 0.0 | 0 | 56 |
| f_long_a__bel_body.glb | 2413 | 27212 | 0 | 0.0 | 0 | 0 |
| f_long_a__female_medium_hourglass_a.glb | 2414 | 27187 | 0 | 0.0 | 0 | 0 |
| f_long_a__ilyra_body.glb | 2431 | 27621 | 0 | 0.0 | 0 | 6 |
| f_long_a__mira_body.glb | 2407 | 27005 | 0 | 0.0 | 0 | 0 |
| f_long_a__ness_body.glb | 2390 | 26598 | 0 | 0.0 | 0 | 0 |
| f_long_a__player_archer.glb | 2379 | 26367 | 0 | 0.0 | 0 | 0 |
| f_long_a__player_elementalist.glb | 2390 | 26661 | 0 | 0.0 | 0 | 0 |
| f_long_a__rohesia_body.glb | 2411 | 27126 | 0 | 0.0 | 0 | 0 |
| f_long_a__ysara_body.glb | 2415 | 27205 | 0 | 0.0 | 0 | 0 |
| f_long_b__ayla_body.glb | 2587 | 32150 | 0 | 0.0 | 0 | 41 |
| f_long_b__bel_body.glb | 2391 | 27221 | 0 | 0.0 | 0 | 12 |
| f_long_b__female_medium_hourglass_a.glb | 2392 | 27203 | 0 | 0.0 | 0 | 11 |
| f_long_b__ilyra_body.glb | 2418 | 27828 | 0 | 0.0 | 0 | 10 |
| f_long_b__mira_body.glb | 2382 | 26962 | 0 | 0.0 | 0 | 12 |
| f_long_b__ness_body.glb | 2364 | 26537 | 0 | 0.0 | 0 | 17 |
| f_long_b__player_archer.glb | 2352 | 26276 | 0 | 0.0 | 0 | 10 |
| f_long_b__player_elementalist.glb | 2362 | 26543 | 0 | 0.0 | 0 | 10 |
| f_long_b__rohesia_body.glb | 2392 | 27212 | 0 | 0.0 | 0 | 7 |
| f_long_b__ysara_body.glb | 2397 | 27314 | 0 | 0.0 | 0 | 18 |
| m_crop__male_brute_muscular.glb | 299 | 5975 | 0 | 0.0 | 0 | 0 |
| m_crop__male_regular.glb | 326 | 6643 | 0 | 0.0 | 0 | 0 |
| m_crop__player_necromancer.glb | 349 | 7271 | 0 | 0.0 | 0 | 0 |
| m_crop__player_warrior.glb | 285 | 5717 | 0 | 0.0 | 0 | 0 |
| m_slick__male_brute_muscular.glb | 752 | 9478 | 0 | 0.0 | 0 | 0 |
| m_slick__male_regular.glb | 780 | 10158 | 0 | 0.0 | 0 | 0 |
| m_slick__player_necromancer.glb | 802 | 10770 | 0 | 0.0 | 0 | 0 |
| m_slick__player_warrior.glb | 738 | 9203 | 0 | 0.0 | 0 | 0 |
| m_wavy__male_brute_muscular.glb | 707 | 9414 | 0 | 0.0 | 0 | 0 |
| m_wavy__male_regular.glb | 736 | 10129 | 0 | 0.0 | 0 | 0 |
| m_wavy__player_necromancer.glb | 758 | 10744 | 0 | 0.0 | 0 | 8 |
| m_wavy__player_warrior.glb | 687 | 9072 | 0 | 0.0 | 0 | 0 |

## Known limits
- NOT TESTED in Godot or with game animations (idle/walk/run/attacks); only Python skinning checks and Blender renders.
- m_slick is the original slicked-back design (reads like a wrapped band); it got the new cap hairline and a few temple wisps, no full bangs.
- A few tiny glint shards at card tips on the bob in some lights (original card tips).
- Wavy/long bangs are generated cards, not hand-sculpted; check in engine lighting.
- A tint is a colour multiply on a grayscale texture; palette values are tuned for natural hair.
