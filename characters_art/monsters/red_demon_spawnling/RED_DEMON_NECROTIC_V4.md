# red_demon_spawnling_anim_v4_necrotic.glb (Necrotic Fiend v4)

ADD-ONLY. Does not replace red_demon_spawnling_anim_v3.glb (v3 is unchanged). NOT TESTED IN GODOT. Approved by Brian (heart reaction on the preview sheet, Dec 20, 2026).

- Same rig as v3: 55 nodes, 52 joints, 10 clips (identical names, channels, keys, durations). glTF validator: 0 errors.
- Mesh: v3 plus a recessed snarling mouth (pit carved into the closed snout; 69 verts moved, max 22 mm) and 15 rigid 3D teeth (750 verts / 1,170 tris appended). Totals 22,513 verts / 23,934 tris. Teeth weights are copied from the nearest lip/jaw verts (not 100% Head, because the v3 chin is mostly Neck-weighted).
- Textures: four 2048 WebP (EXT_texture_webp, required): baseColor, normal (near-lossless), ORM (R=AO, G=roughness), emissive (eye irises only, factor 0.5). Matte organic PBR: skin pores/creases/veins/scars, weathered keratin horns with charred tips, striated claws, coarse frayed loincloth. Keep-blacks: albedo p5 0.0106 (v3 0.0187), 0 dark texels lifted.
- Let Godot VRAM-compress on import. To use: point `imp` and `raver` at this file.
