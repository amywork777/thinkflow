# Thinkflow hidden-lining hardware — fit prototype

The exterior is an ordinary charcoal beanie or sage cap. All pods, leads and LEDs are concealed inside removable lining; no visible circuit, hard frame, cable or technology badge. The exterior CAD is a textile styling envelope, **not a printable hat**, and not proof of a comfortable physical fit.

Studio: open this folder as its own project and run `src/pods.py` or `src/headwear.py` with text-to-cad. Build123d source is authoritative. No Studio settings or other projects are modified. Printable parts are separate: electrode pod, textile clip, electronics tray, lid and battery cradle. STEP/STL exports are provided under matching folders; rendering is separate and sequential.

## Fit assumptions and limitations

Electrode: purchased 15 mm OpenBCI metal comb snap contact in a 15.6 mm adjustable pocket. The base thickness/snap geometry must be measured on the delivered part; the 2.0 mm seat depth and 11 mm rear connector opening are assumptions. The shell is 3.8 mm tall; a nominal 5 mm comb should extend roughly 3 mm below the 2 mm seat rather than being recessed. Verify the actual base thickness and tip projection. Print one pod and test it before printing a set. Contact retention uses the split pocket plus textile retention, not a rigid screw pressing into the scalp. Add soft washable padding around, never over, the conductive contact. PETG shells are not certified for prolonged skin contact.

Pods are carried by short internal webbing loops sewn into a removable lining; the separate U-clip grips a folded tab. The clip has a 2.8 mm gap; fabric thickness, grip and fatigue are unvalidated. Pod flange slots are 3 × 10 mm. Conceal the wire bundle in a soft internal channel with slack at each pod. Electrode pins face inward; nothing protrudes through the outer fabric.

The electronics tray is 74 × 74 × 25 mm excluding textile ears. Cyton/Ganglion PCB footprints are about 61.2 mm square. The board rests above the battery on insulating supports and is retained with an insulating strap; vendor mounting holes are not assumed interchangeable. Confirm header, switch, antenna and cable clearances physically. The battery cradle has a 38 × 31 mm internal footprint for the specified 36 × 29 mm cell; retain loosely with a strap, never compress the pouch.

A stock board **cannot fit inside a conventional narrow cap back strap**. The cap concept uses a concealed rear-panel pocket above the adjustment strap; the beanie uses a deeper fold/lining pocket. The stock enclosure may feel bulky or change the silhouette. A genuinely slim everyday cap likely requires a custom narrow PCB, which is outside this prototype. The garment envelope is generous and unvalidated on a head; the separate cutaway shows intent, not a verified anthropometric assembly. No physical wear test has been performed.

## Montage

`montages.json` lists the laboratory 17-channel set and proposed 8/4-channel subsets. Measure international 10-10 positions on the wearer; do not transfer the illustrative CAD coordinates as an anatomical template. Ear reference/bias contacts and leads also remain inside the lining/ear area where practical, without forcing uncomfortable pressure.

Consumer dry electrodes, hair, movement and sparse channels are expected to decode worse than the averaged laboratory recordings. The magnitude has not been established on this hardware. Never pad missing channels with zeros and call it the lab decoder. Sparse-channel retraining, stimulus timing, individual calibration and held-out accuracy checks are required.

## Assembly

1. Print one pod and clip in PETG, 0.2 mm layers, 0.4 mm nozzle; check fit and smooth edges. Print the tray open side up, lid flat, clip on its modeled side. Use the manufacturing-check report and slicer inspection before printing.
2. Fit purchased contacts, attach snap leads, and route them inside the removable lining. Secure loose cable loops; keep all hardware off bare scalp except the intended contacts and soft pads.
3. Install the battery cradle and board with insulating retention. Close with M2.5 screws sized to avoid penetrating the floor. No charging while worn. Remove all electronics before washing.
4. Mark measured electrode positions and run the setup/calibration flow. This is a non-medical research prototype, not a certified wearable.

See `BOM.md` for verified vendor links, prices, incompatible alternatives and budget assumptions.

The illustrated lining opening is approximately 194 × 224 mm (an intentionally generous envelope, not a standard-size fitted cap). Measure the wearer's head and alter the textile pattern before use. The print-volume estimate is about 80 g of solid PETG for an eight-pod set plus tray/lid/cradle/clips, before board, battery and leads; actual sliced mass depends on settings. This is not yet an ultralight fashion product. The stock-board size is the dominant constraint.

The board kit battery may differ from Adafruit 1578; the cradle fits that specified optional cell only. Measure the supplied battery before choosing or modifying the cradle. Use four M2.5 × 6 mm lid screws with appropriately prepared pilot threads; verify engagement on a test print.
