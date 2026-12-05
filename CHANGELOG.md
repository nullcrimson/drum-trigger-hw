# Changelog

Board revisions are git tags (`rev-a`, `rev-b`). Reference designators changed between rev A and
rev B (re-annotation); parts are named by function where the reference differs.

## rev B

Not yet ordered.

### Fixes

- 1/4" jacks rotated 180 degrees: pad names now match Neutrik ST-NMJ6HCD2 / ST-NMJ4HCD2 (rev A: no
  trigger signal or audio output at the jacks)
- Jack nets rerouted
- Jack 3D model orientation corrected in the project footprints
- USB-C: board tab at the USB-C edge (13.7 mm wide, 2.5 mm deep)
- USB-C: J1 moved 2.5 mm toward the wall (rev A: plug could not seat)
- USB fan-out rerouted

### Mechanical

- Jacks moved 0.9 mm toward the end walls (nose 0.26 mm from the inner wall)
- One M2 mounting hole H1 near USB-C; second hole removed
- Enclosure placeholder ENC1 (Hammond 1590BB, 3D view only, not in BOM or position files)

### Circuit

- VBUS soft start (P-FET) added
- Input fuse removed
- Clamps on the output jack-detect lines
- Extra decoupling on the boost / inverter converter

### Layout

- Net classes: AudioOut 0.5 mm, Power 0.6 mm (VBUS, raw VBUS), Supply 0.4 mm (DAC negative rail)
- +3V3 trunk 1.0 mm on the power layer
- Net class patterns use re-annotation-stable net names
- `.kicad_dru` updated for the renamed raw VBUS net
- Vias moved out of small SMD pads (0402 / 0603 / SOT-23 / 0805)
- U5 / U9 ground-pad thermal vias 0.2 mm -> 0.3 mm drill (standard via class at JLC)
- Decoupling moved closer: DAC charge pump, AVDD, microSD supply, ADC filter caps
- Audio output protection moved next to the output jacks
- Ring DC-sense resistors moved next to the input jacks
- Starved thermals and clearance violations fixed
- Silkscreen purpose labels: USB, IN 1/2, OUT L/R, PROG, microSD, I2S, EN, BOOT, PAIR, test-point
  nets
- Board text "rev B"
- Bottom silkscreen: designer credit and QR code (`Logo_DesignedBy`)
- Pin label windows: PROG frame around J4 (`PinLabel_PROG`), I2S table beside J6 (`PinLabel_I2S`)
- JLC order-number placeholder text removed (order with "Remove Mark")

### BOM

- C32: LCSC C57112 (0603) -> C15195 (0402)
- C2 / C3: Spec case B -> case A (EIA-3216-18)
- C8: Spec X7R -> X5R or X7R
- U9: description "onboard antenna" -> U.FL connector
- DNP (hand-soldered): jacks J2 / J3 / J5 / J7, headers J4 / J6
- Test points and mounting hole excluded from the position file

### Schematic

- Page numbers in reading order: block diagram, power, trigger input, analog front end, ADC
  buffers, MCU, storage, audio, MIDI

### Known open items

- Hammond drawing (113.83 mm inside length) vs STEP model (115.0 mm): measure the box
- OUT L on the right when facing the output wall
- MIDI not on the board

## rev A

Tagged `rev-a`. First complete layout; not ordered.
