# Geometry and manufacturing checks

**Scope:** the checks below cover original printable parts and the legacy analytic garment envelope. They do not certify the newly downloaded artist-mesh assemblies. New montage placement uses a uniformly scaled standard electrode reference; no scalp scan, garment fit, cable clearance or contact-pressure validation is claimed.

Built in the installed Studio/text-to-cad engine, cad 0.11.19, without updating/restarting the existing server or changing settings. Source uses the supported build123d model contract. All five printable parts built as one valid solid each and exported to STEP and STL.

General PETG FDM rules, 0.4 mm assumed nozzle, 0.2 mm intended layers, 220 × 220 × 250 mm build volume:

| Part | Bounds mm | Minimum measured wall | Result |
|---|---|---:|---|
| Electrode pod | 36 × 23.98 × 3.8 | 1.8 mm | OK; first-layer hole spread advisory |
| Textile clip | 22 × 6 × 8 | 1.6 mm | OK |
| Electronics base | 90 × 74 × 25 including ears | 2 mm | OK after closing narrow pillar gaps |
| Electronics lid | 74 × 74 × 2 | 2 mm | OK; first-layer hole spread advisory |
| Battery cradle | 42 × 35 × 8 | 1.6 mm | OK |

The first internal layout failed interference checks (eight overlapping pairs). Rear pocket separation, tab orientation and illustrative textile positions were corrected. Final exact check: **11 parts, no two share volume at the modeled pose**. `src/check_layout.py` verifies all hardware solids are inside the reduced cap lining cavity; a deliberately displaced pod is rejected by the same containment predicate. This envelope is smaller than the beanie crown. Exterior garment models contain no exposed electronics or cables.

These are geometry checks, not physical certification. They do not validate printed fit, clip fatigue/grip, electrode contact force, scalp clearance, comfort, electrical isolation, battery thermal behavior, garment stretch, real PCB component heights, or wiring interference. The garment is a generous styling envelope, not a measured head scan. Slicer inspection and one-part fit prints are still needed. The STEP/STL files are prototype parts, not a validated consumer wearable. The rules are general design guidance, not a particular print shop's acceptance criteria.

Reproduce:

```sh
cad run hardware/src/exports.py
cad run hardware/src/check_layout.py
# IDs are printed by the builds.
cad model interference <concealed_layout_id>
cad model dfm <part_id> --process printing --technology fdm --material petg --build-volume 220x220x250
```

Revision: the electrode seat was reduced to 2.0 mm and pod height to 3.8 mm to expose nominal comb tips. Re-export, DFM, interference and reduced-cap-cavity checks all passed again. Exact pod material volume is 1,462.03 mm³. This checks the housing, not the purchased electrode geometry.
