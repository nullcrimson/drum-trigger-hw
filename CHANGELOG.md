# Changelog

Board revisions are tagged in git (`rev-a`, `rev-b`). Reference designators changed between the
two revisions (the schematic was re-annotated), so the parts below are named by function first.

## rev B

Not yet ordered.

### Fixes that would have stopped rev A from working

- **1/4" jack pinout.** The NMJ6HCD2 / NMJ4HCD2 footprints were placed with the nose toward the box
  wall, but the pad names assumed the opposite direction. The real jack sits rotated 180 degrees
  against the pad names (pad T = real SN, R = RN, S = TN), so on rev A no trigger signal or audio
  output reached the jacks. All four jacks are rotated 180 degrees, so the pads now match Neutrik's
  drawings ST-NMJ6HCD2 / ST-NMJ4HCD2. The jack nets are rerouted, and the 3D model orientation
  is corrected in the project footprint library.
- **USB-C did not fit the enclosure.** The receptacle sat 3-4 mm behind the inner wall, so a plug
  could not seat. The board has a new 13.7 mm wide tab at the USB-C edge, and J1 moved 2.5 mm
  toward the wall. A collision check of the board against Hammond's STEP model leaves 0.7 mm
  between the shell and the inner wall. The USB fan-out is rerouted.

### Mechanical

- The jacks moved 0.9 mm toward the side walls. The nose tip is now 0.26 mm from the inner wall,
  so the board still drops straight into the box. A spacer and the jack's panel nut through the
  wall now clamp each jack to the box.
- One M2 mounting hole (H1) near USB-C; the second hole was removed.
- An enclosure placeholder footprint (ENC1, board only, not in the BOM or position files) shows
  the Hammond 1590BB at 40 % opacity in the 3D viewer. Its STEP model is not committed; see
  `hardware/3dmodels/README.md`.

### Circuit

- VBUS soft start (P-FET) added; the input fuse was removed.
- Clamps on the output jack-detect lines.
- Extra decoupling on the boost / inverter converter.

### Layout

- Net classes: AudioOut (0.5 mm) for the line outputs after the DAC filter, Power (0.6 mm) for
  VBUS and the raw USB VBUS, Supply (0.4 mm) for the DAC negative rail. The +3V3 trunk from the
  regulator to the module is 1.0 mm on the power layer (down to 0.4-0.8 mm on Top near the parts).
  The net class patterns now use net names that survive re-annotation.
- Custom rules (`.kicad_dru`) updated for the renamed raw VBUS net.
- Vias moved out of small SMD pads (0402 / 0603 / SOT-23 / 0805), to avoid solder wicking.
- Decoupling moved closer to its pins: DAC charge pump and AVDD, microSD supply, ADC filter caps.
- Audio output protection parts moved next to the output jacks. The ring DC-sense resistors moved
  next to the input jacks.
- Starved thermals and clearance problems fixed. DRC, ERC and schematic parity are clean.
- Silkscreen tidied; purpose labels added (USB, IN 1/2, OUT L/R, PROG, microSD, I2S, EN, BOOT,
  PAIR, test-point net names including VBUS). Board text reads "rev B".

### BOM (checked against the JLCPCB / LCSC library)

- C32 (10 nF): LCSC part changed from C57112 (0603) to C15195 (0402, 50 V X7R, Basic), matching
  its 0402 footprint.
- C2 / C3 (10 uF tantalum): Spec field corrected to case A (EIA-3216-18), matching the part
  (C7171) and the footprint.
- C8 (1 uF 0402): Spec relaxed to X5R or X7R, matching the Basic part C52923 (X5R, 25 V).
- Hand-soldered parts are Do Not Populate, so JLC assembles SMD parts only: the four 1/4" jacks
  (J2, J3, J5, J7), the programming header J4 and the I2S test header J6. Test points and the
  mounting hole are excluded from the position file.
- U9 description corrected: the WROOM-1U has a U.FL connector for an external antenna.

### Known open items

- Enclosure: Hammond's drawing gives 113.83 mm inside length at the opening, while the STEP model
  gives 115.0. Measure the real box before ordering: at 113.83 the jack noses would touch the wall.
- Output channel order: OUT L sits on the right when facing the output side (decide: swap at the
  DAC or in firmware).
- MIDI (3.5 mm TRS) is still not on the board.

## rev A

Tagged `rev-a`. First complete layout; not ordered.
