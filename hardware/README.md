# Thinkflow concealed headwear

Normal fabric outside; removable EEG hardware inside the lining. These are rendered **concept assemblies**, not photographs of a tested wearable. The garment meshes are artist-authored CC BY 4.0 assets: [Baseball Cap by jomalon](https://sketchfab.com/3d-models/baseball-cap-75d11d363e1c4884a714a776049ea4a0) and [Knit Hat – Cap Grey – Beanie by Marc Sawyer](https://sketchfab.com/3d-models/knit-hat-cap-grey-beanie-4493602bc41e482a975482c1830f77fb). [Full license and modification credits](assets/README.md).

| Normal exterior | Cutaway | Exploded assembly |
|---|---|---|
| ![Cap exterior](renders/cap-exterior.png) | ![Cap cutaway with labeled hardware](renders/cap-cutaway.png) | ![Exploded cap assembly](renders/cap-exploded.png) |
| ![Beanie exterior](renders/beanie-exterior.png) | ![Beanie cutaway with labeled hardware](renders/beanie-cutaway.png) | ![Exploded beanie assembly](renders/beanie-exploded.png) |

## What is inside

1. **Eight dry-electrode pods** at nominal Pz, P3/P4, POz, PO7/PO8 and O1/O2 positions. Placement uses MNE's standard coordinate reference, not arbitrary graphic spacing. Actual 10-10 positions must be measured on the wearer. Nominal coordinates do not establish contact pressure or a fit against these garment meshes.
2. **Reference and bias contacts** illustrated at Fpz and AFz inside the front lining. This is a proposed consumer montage, not the laboratory dataset's reference arrangement; it requires its own calibration and electrical review.
3. **Flexible insulated leads** routed toward the rear electronics. The curves illustrate routing intent; they are not a manufactured flex PCB, verified cable lengths or a bend-radius/strain-relief design.
4. **Board and battery** in a removable rear lining pocket above the cap strap, or behind the beanie fold. The board is shown at its approximately 61.2 mm square envelope; chips are representative graphics, not a vendor PCB reproduction. The 36 × 29 × 4.75 mm battery matches the optional BOM cell. Remove electronics before washing and remove the battery assembly for charging.

A stock OpenBCI board **does not fit inside a normal narrow cap strap**. The rear-panel pocket is an explicit compromise. The images preserve an ordinary outer silhouette, but scalp clearance, comfort and a physically concealed stock-board fit remain unresolved. A genuinely thin strap implementation needs a new narrow board; none is claimed here. Transparent/removed fabric and separated components appear only in explanatory views.

## Open in Studio / reproduce

Open this folder as a separate Studio project. `src/pods.py` is the authoritative build123d source for the printable parts; STEP/STL exports are in their matching folders. The new composed mesh assemblies in `GLB/cap-*.glb` and `GLB/beanie-*.glb` can be opened directly in Studio. Original downloaded meshes remain in `assets/`.

```sh
# From the repository root; one render process at a time.
cad run hardware/render_collection.py cap exterior
cad run hardware/render_collection.py cap cutaway
cad run hardware/render_collection.py cap exploded
cad run hardware/render_collection.py beanie exterior
cad run hardware/render_collection.py beanie cutaway
cad run hardware/render_collection.py beanie exploded
```

Add `--draft` for lower-resolution previews. Rendering uses the installed Studio CAD engine, Blender's factory scene and CPU rendering; no personal Studio/Blender settings are loaded or changed. `.blend` working scenes are saved under ignored `hardware/tmp/`; source scripts, GLBs, licensed assets and final PNGs are public.

## Printable pod assumptions

The electrode pod is 3.8 mm high with a nominal 15.6 mm pocket and 2 mm seat for a purchased 15 mm comb contact. The real electrode base and snap connector must be measured. Print one pod first; use soft washable padding around the contact and textile retention instead of a rigid scalp clamp. PETG shells are not certified for prolonged skin contact.

The electronics tray is 74 × 74 × 25 mm, excluding its textile ears. Supports and insulating retention need a physical component-clearance check; vendor mounting holes are not assumed interchangeable. The battery cradle fits the specified optional 36 × 29 mm cell, not necessarily the kit's supplied battery. Do not compress a pouch cell. Use four M2.5 × 6 mm lid screws after verifying engagement on a test print.

Five original printable parts passed general PETG geometry checks. The previous analytic-envelope containment check applies **only to the legacy CAD reference**, not the newly downloaded garments. No mesh render proves scalp clearance, wiring safety or wearable comfort. See [checks](CHECKS.md) and [priced BOM](BOM.md).

Consumer dry electrodes, hair, motion and fewer channels are expected to degrade decoding relative to averaged lab data. No consumer-headset accuracy or imagined-intent accuracy has been established on this assembly.

## SSVEP montage

The new [SSVEP picker](../ssvep/README.md) can use two existing O1/O2 contacts. Its four/six/eight-channel laboratory comparisons also use **Oz**, which is not in this original eight-pod layout. Relocate and individually fit a pod at Oz to match those comparisons; Pz and Oz are not interchangeable labels. Other posterior mappings are accepted by the software but their performance is not the reported montage comparison. The images have not been silently relabeled.
