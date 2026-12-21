# Sanctuary 2K matte realistic skin + detail-normal pass (skin_v2)

Staged locally for Brian's approval. **Nothing pushed to GitHub. No live file changed.** Add-only: every file is new (`<basename>_skin_v2.glb`); the engineer switches bodies over after approval.

## What changed (skin material only)

- Only the material whose name contains `skin` (`skin`, or `skin_ayla` on player_archer) was edited. New 2K images were appended to the end of the binary chunk; the original binary bytes are unchanged.
- Base colour: 2K WebP (q92). Normal: 2K WebP lossless. ORM: 2K WebP lossless (R = original AO, G = roughness, B = metallic 0).
- `baseColorFactor` set to [1,1,1,1] because the new texture carries the skin colour. `roughnessFactor` 1.0 (ORM G used), `metallicFactor` 0.0, `KHR_materials_specular.specularFactor` 0.28. Extensions used: EXT_texture_webp, KHR_materials_specular.
- Roughness (ORM G, skin texels): min ~0.757 on lips, median ~0.831, max ~0.847 on dry arms/legs/cheeks. Forehead/nose centre 0.775, lips 0.765 before pore variation.
- Female normals: the 2K Female1 bake (player_archer_v4_body / female1_base_v1), with the baked scalp hair-strand relief flattened so it does not show under modular hair. Lip/brow feature relief halved.
- Male normals: derived from the MakeHuman male skin albedo micro-relief (high-pass) weighted by the MPFB 2K `mpfb_face` mask, strength 9 (tuned down from 22 after Blender close-ups showed the painted stubble turning into gravel bumps). Painted-feature relief is off on males so beards/brows do not become grooves. Scalp flattened.
- Geometry, UVs, skin weights, joints, nodes and animations are byte-identical to each source (original BIN is a prefix of the new BIN; accessors/meshes/nodes/skins/animations JSON identical). Other materials (linen, eyes, baked hair locks) are unchanged.

## Files

| file | source GLB | MH CC0 skin | mode / tone target | normal | roughness before -> after (min/median/max) | normal before -> after | bytes | sha256 |
|---|---|---|---|---|---|---|---|---|
| `female_curvy_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/female_curvy.glb` | `middleage_caucasian_female` | tone, own displayed skin median | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.28 | 2017468 | `3ec24f46196290be5286a14315d926c6c439d18870416e655b72e201671a60af` |
| `female_medium_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/female_medium.glb` | `young_caucasian_female2` | tone, own displayed skin median | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.24 | 1912292 | `123260571cb2a4f7704d733bfba9c42e9af11542abe05fbeec223495867ac0fa` |
| `female_medium_hourglass_a_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/female_medium_hourglass_a.glb` | `young_caucasian_female` | tone, own displayed skin median | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.24 | 1993192 | `661d475ada0edd8724ccdbb93dbf879fedac8383ed2e5aab41858bafde1f3916` |
| `female_medium_hourglass_b_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/female_medium_hourglass_b.glb` | `young_asian_female` | tone, own displayed skin median | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.24 | 1933456 | `9dfb0c5b182a61c6d484b0b239eff368fce25b6b0887e190585b5d0f661007b9` |
| `female_skinny_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/female_skinny.glb` | `young_caucasian_female` | tone, own displayed skin median | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.22 | 1992280 | `aa24d83bdfa43a164fd5a079f5fd17400e6c125bbc52e35c7a5844e6556deece` |
| `female_thick_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/female_thick.glb` | `middleage_asian_female` | tone, own displayed skin median | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.20 | 1922436 | `5154620ca62beec4c28ea5e4c8da6e0b4edddb11a4200264eaa957c5e39d4335` |
| `female_tiny_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/female_tiny.glb` | `young_caucasian_female2` | tone, own displayed skin median | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.32 | 1936608 | `c68407b0c90753694b3ad61a398d9ba92af0dc9cbd51e41976438f7022dc003e` |
| `male_brute_heavy_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/male_brute_heavy.glb` | `middleage_caucasian_male` | tone, own displayed skin median | derived male 2K | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.57 | 3525880 | `4bd0e9aaaefc7b45db820ed2c5d6e0200a192959343c0f46d093a6160b9a5a59` |
| `male_brute_muscular_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/male_brute_muscular.glb` | `middleage_caucasian_male` | tone, runtime tint #B08970 | derived male 2K | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.57 | 3524752 | `70b544f19bc4a6ab67db1892029feb5008353ea07433c5ee7b96d761c90229ed` |
| `male_regular_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/male_regular.glb` | `young_caucasian_male2` | tone, runtime tint #C4A890 | derived male 2K | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.33 | 3505160 | `cecffc6851fced9baa2a7ebe3f5a94919689596e3dd1306a79eeb72dee4b1c7c` |
| `male_skinny_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/male_skinny.glb` | `young_caucasian_male` | tone, own displayed skin median | derived male 2K | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 4.55 | 3858216 | `3d34103d1a7863ef1ffd76fd75d3534e7830dd544eb5f585ae616f5303c1e8b3` |
| `male_vshape_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/bodies/male_vshape.glb` | `young_asian_male` | tone, own displayed skin median | derived male 2K | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.31 | 3444960 | `c8302688c48d7f14cb158cb89f658e05f343a65655f133568110e8620b2fe5f0` |
| `player_warrior_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/players/player_warrior.glb` | `young_caucasian_male2` | tone, own displayed skin median | derived male 2K | 0.50 (constant) -> 0.757/0.831/0.847 | 1024px, mean|xy-128| 0.53 -> 2048px, mean|xy-128| 3.34 | 3482972 | `871bfff1ba6250b44d5188c872045a7f1b505ea645d87e888090e85b269f7134` |
| `player_necromancer_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/players/player_necromancer.glb` | `young_caucasian_male` | tone, own displayed skin median | derived male 2K | 0.50 (constant) -> 0.757/0.831/0.847 | 1024px, mean|xy-128| 0.60 -> 2048px, mean|xy-128| 4.32 | 3855528 | `ee2c358ff589a13753e19225cf200117c1aa2c5ee1310a67e65707b23c0d8842` |
| `player_archer_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/players/player_archer.glb` | `young_caucasian_female` | detail, own displayed skin median | Female1 2K bake | 0.28-0.84 (map x 1.0) -> 0.757/0.831/0.847 | 1024px, mean|xy-128| 0.92 -> 2048px, mean|xy-128| 3.88 | 2412412 | `6b50a92e91b6864c3bc7bf8b1399601164780cb6d1d42e6878df4b081c0cc343` |
| `player_elementalist_skin_v2.glb` | `/workspace/sanctuary-assets/characters_art/players/player_elementalist.glb` | `young_caucasian_female2` | tone, own displayed skin median | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | 1024px, mean|xy-128| 0.51 -> 2048px, mean|xy-128| 3.28 | 1991844 | `96765a85f87fde28ee40ba426b4d332f56278152f58f45cc60a273ab84927a5e` |
| `npc_ysara_body_hair_skin_v2.glb` | `/workspace/sg_dng/assets/sa/characters_art/npcs/hair_faces/npc_ysara_body_hair.glb` | `young_caucasian_female` | tone, runtime tint #C4A08C | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.26 | 4233100 | `3fb7c5be5789256c8c01a4ecbc80c1eb76b08f59c6cf6f4c0a62910dbf15d9d4` |
| `npc_ilyra_body_hair_v2_skin_v2.glb` | `/workspace/sg_dng/assets/sa/characters_art/npcs/hair_faces/masters/npc_ilyra_body_hair_v2.glb` | `middleage_caucasian_female` | tone, own material baseColorFactor | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.24 | 4376680 | `0c0a88704560d939e89169188521b2be6d6ae22c2ee931aab3cdecd080084c1e` |
| `npc_mira_body_hair_skin_v2.glb` | `/workspace/sg_dng/assets/sa/characters_art/npcs/hair_faces/npc_mira_body_hair.glb` | `middleage_caucasian_female` | tone, runtime tint #C4A08C | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.30 | 4321508 | `e94a536b54fa4cf0313500be7fa1a4d1687083782c31a15fa73e8e82ff2f44be` |
| `npc_ness_body_hair_skin_v2.glb` | `/workspace/sg_dng/assets/sa/characters_art/npcs/hair_faces/npc_ness_body_hair.glb` | `young_caucasian_female2` | tone, runtime tint #B08970 | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.22 | 4113080 | `c877f5729d9af473bafb18db3d429f2e76e70717f340ec1e7035c68d2b410ea2` |
| `npc_bel_body_face_v3kskel_skin_v2.glb` | `/workspace/sg_dng/assets/sa/characters_art/npcs/hair_faces/npc_bel_body_face_v3kskel.glb` | `young_caucasian_female2` | tone, own displayed skin median | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.53 | 2524924 | `13cf33caf1b11c04d3e66c343abaf831775c5df5ef6c03ca440accaec53dfe7c` |
| `npc_rohesia_body_face_v3kskel_skin_v2.glb` | `/workspace/sg_dng/assets/sa/characters_art/npcs/hair_faces/npc_rohesia_body_face_v3kskel.glb` | `middleage_caucasian_female` | tone, own displayed skin median | Female1 2K bake | 0.50 (constant) -> 0.757/0.831/0.847 | none -> 2048px, mean|xy-128| 3.53 | 2601000 | `fa560800817860c89897868a7fba7aaaf1b88b7da3459645f40ae358d16c90b4` |
| `ayla_phimn_body_v3kskel_skin_v2.glb` | `/workspace/sg_dng/assets/sa/characters_art/npcs/ayla_phimn/ayla_phimn_body_v3kskel.glb` | `young_caucasian_female` | detail, own displayed skin median | Female1 2K bake | 0.28-0.84 (map x 1.0) -> 0.757/0.831/0.847 | 2048px, mean|xy-128| 0.86 -> 2048px, mean|xy-128| 4.38 | 2756164 | `c8dab1d49bfe450b81079d3f40973a3cbb112ea9aa2b9a01131466b38b2579e3` |
| `ayla_phimn_body_tone_skin_v2.glb` | `/workspace/sg_dng/assets/sa/characters_art/npcs/ayla_phimn/ayla_phimn_body_tone.glb` | `young_caucasian_female` | detail, own displayed skin median | Female1 2K bake | 0.28-0.84 (map x 1.0) -> 0.757/0.831/0.847 | 2048px, mean|xy-128| 0.86 -> 2048px, mean|xy-128| 3.94 | 2648588 | `87fb43290a810619dd059303bf5744a99db2c552679331e94642b51a68380d3a` |

## Verification

- gltf-validator 2.0.0-dev.3.10: all 24 files **0 errors**. Warnings are the same kinds the sources already carry (generated tangent space, skinned mesh node not root, unused objects) plus, where the old skin texture is no longer referenced, one UNUSED_OBJECT on that old texture. Godot generates tangents on import (`ensure_tangents`).
- Vertex, triangle, joint and animation counts match each source 1:1. These body GLBs carry 0 embedded animation clips (clips live in separate files), so 0 = 0.
- Keep-blacks: brows, lashes, eye recesses and painted dark features were carried over from each original texture and kept at or below their original darkness; Ayla/archer grey-blue skin and red markings kept (detail mode).

## Not upgraded

- Wolcen and Quill bodies use a different UV layout and share one material across skin, outfit and props, so a MakeHuman skin drop-in would also repaint clothing. Left unchanged.

## Engine notes

- Runtime NPC skin tint: Ysara/Mira (#C4A08C), Ness (#B08970), and tinted uses of male_regular (#C4A890) / male_brute_muscular (#B08970) multiply their tint over the skin albedo. The v2 texture already holds the intended displayed colour, so until the tint is set to white those NPCs will look darker than intended. Shared bodies that are also used untinted were not pre-divided.
- `town_npc.gd` `_grade_rb` currently forces NPC skin roughness to 0.48; the Game Engineer confirmed he will remove that override so the v2 roughness map is respected.
- Preview: `previews/skin_matte_v2_before_after.jpg` (Blender Cycles; Ysara Before is shown with her in-game tint applied).

## Licence

- Skin albedo sources: MakeHuman system asset pack skins, CC0.
- Female detail normal: baked earlier from the preloaded Female1 body. Male detail normal: derived from MakeHuman CC0 skin albedo + MPFB detail masks (MPFB data, CC0).
