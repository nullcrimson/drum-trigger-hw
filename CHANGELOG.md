# Changelog

Board revisions are git tags (`rev-a`, `rev-b`). Reference designators changed between rev A and
rev B (re-annotation); parts are named by function where the reference differs.

## rev B

Not yet ordered.

### Box change: Hammond 1591XXGSBK (ABS, smooth walls)

- Board outline 110.20 x 90.00 mm (KiCad X 94.90 to 205.10, Y 55.00 to 145.00), centred in the box (0.76 mm
  to both long walls), corner notches r 4.12 mm around the four lid-screw bosses
- Enclosure placeholder ENC1 is now the Hammond 1591XXGSBK (box, lid, lid screws); the drawing layer shows its
  inner wall at board level and the four corner boss tubes
- Whole layout moved 1.10 mm toward the USB-C wall (KiCad dY -1.10)
- Jacks J2 / J3 moved to X 111.30 and J5 / J7 to X 188.70 (2.10 mm toward the end walls), soldered
  with printed spacers between nut and wall; jack nets rerouted
- Jack pin holes 1.5 mm (were 1.4), library footprints updated to match
- Notch 5.56 x 0.95 mm in the USB-C edge (KiCad X 147.22 to 152.78) for the lid's friction tab; the lid stays stock
- Jack labels IN 1 / IN 2 / OUT R moved 2.10 mm back toward the board centre, off TP6, TP10 and LBL2

### Fixes

- 1/4" jacks rotated 180 degrees: pad names now match Neutrik ST-NMJ6HCD2 / ST-NMJ4HCD2 (rev A: no
  trigger signal or audio output at the jacks)
- Jack nets rerouted
- Jack 3D model orientation corrected in the project footprints
- USB-C: board edge extended 3.9 mm along the whole USB-C side (board 106 x 83.9 mm, USB-side
  corner chamfers 6 mm), so the J1 receptacle sits in the box wall behind a 9.44 x 3.70 mm cutout
- USB-C: J1 moved 4.2 mm toward the wall, to Y 58.255 (rev A: plug could not seat)
- USB fan-out rerouted
- Output channel order: OUT L is on the left seen from outside. U10 OUTL feeds the J7 chain and
  OUTR the J5 chain (R83 / R92 and C83 / C88 trade places at the DAC); jack sense JACK_L = GPIO35
  (J7), JACK_R = GPIO40 (J5); silkscreen J7 "OUT L", J5 "OUT R"

### Mechanical

- Jacks moved 0.9 mm toward the end walls (nose 0.26 mm from the inner wall)
- One M2 mounting hole H1 near USB-C; second hole removed
- Enclosure placeholder ENC1 (Hammond 1590BB, 3D view only, not in BOM or position files)
- Box inner outline at board level (from the Hammond STEP, 7.35 mm below the rim) with the four
  lid-screw holes on Dwgs.User, replacing the rev A sketch
- The board goes into the box tilted about 10 degrees, USB-C first

### Circuit

- VBUS soft start: P-FET Q1 between the raw USB VBUS and VBUS (the rev A Q1 was the microSD power
  switch, now Q2)
- Input fuse F1 removed
- BAV99 clamps (D24, D26) on the output jack-detect lines
- TPS65131 converter: three extra 100 nF decoupling capacitors (17 capacitors on its nets, rev A 14)
- microSD supply discharge: R117 (10 k) from SD_VDD to GND, so a power cycle through Q2 resets the
  card
- I2C expansion port J12 (JST SH 4-pin vertical, Qwiic pinout: GND, +3V3, SDA, SCL) for the display
  and the encoder board: I2C_SDA on GPIO42, I2C_SCL on GPIO41, 4.7 k pull-ups R118 / R119, 100 nF C95 at
  the connector, pin label LBL3; the MIDI labels moved to GPIO18 (MIDI_RX) and GPIO8 (MIDI_TX)
- New KiCad project `hardware/encoder-board/`: the rotary encoder board behind the face, on the I2C port

### Layout

- New net classes: AudioOut 0.5 mm (line outputs and their TVS nets), TriggerIn 0.5 mm (jack to
  ferrite bead); the DAC negative rail (U10 VNEG) added to Supply 0.4 mm. Power stays 0.5 mm, with
  the `.kicad_dru` rule for 0.6 mm VBUS tracks
- Raw VBUS net named `/Power/VBUS_RAW` (rev A `Net-(F1-Pad1)`); net class patterns and `.kicad_dru`
  rules use the new name
- +3V3 trunk 1.0 mm on the power layer (rev A 0.4 mm)
- Vias moved out of pads smaller than 1.0 mm (11 in rev A, none in rev B)
- Vias also moved out of the supply-capacitor pads on -5V_PRE, -5VA and +3V3 (1206 / 0805,
  rings 0.19-0.81 mm from the pad edge)
- +3V3 copper area around the AMS1117 tab on the top layer (about 47 mm2), tab connected solid
  instead of thermal spokes
- -5V_PRE test point moved 1.7 mm clear of the +5VA capacitor pad (was 1.2 mm), so a probe clip
  cannot bridge the rails
- U5 / U9 ground-pad thermal vias 0.2 mm -> 0.3 mm drill (standard via class at JLC)
- Second vias in the supply paths: VBUS at Q1 (to In2) and at the U1 input, +3V3 at the U1 output
- Decoupling moved closer: DAC VNEG capacitor C85 2.4 mm from its pin (rev A 4.4 mm), microSD
  supply capacitors C94 / C93 1.4 / 2.8 mm from the socket pin (rev A 4.8 / 6.3 mm)
- Output TVS diodes D25 / D27 moved toward the output jacks: 13.6 / 15.1 mm from the jacks (rev A
  25.5 / 29.3 mm)
- Stackup copper finish ENIG -> HAL SnPb (the board is ordered with HASL with lead)
- Board text "rev B"
- Bottom silkscreen: designer credit and QR code (`Logo_DesignedBy`)
- Pin label windows: PROG frame around J4 (`PinLabel_PROG`), I2S table beside J6 (`PinLabel_I2S`)
- JLC order-number placeholder text removed (order with "Remove Mark")
- Test points TP1-TP10, TP15: wire test loops with ceramic bead (`TestPoint_Loop_Beaded_D2.0mm_Drill0.9mm`:
  2.0 mm pad, 0.9 mm drill, KiCad 3D model); rail test points were SMD pads, GND test points 2.0 mm THT pads with 1.0 mm drill
- TP7 / TP8 stubs (+8V_PRE, -5V_PRE) 0.25 mm -> 0.4 mm

### BOM

- Feed-forward capacitor of the TPS65131 (10 nF, rev B C32, rev A C23): LCSC C57112 (an 0603 part
  on an 0402 footprint) -> C15195 (0402)
- AMS1117 output tantalums C2 / C3: Spec case B -> case A (EIA-3216-18), matching the fitted part
- VBUS capacitor C8 (1 uF, C52923): Spec "X5R or X7R, 16 V or more" added
- U9: description "onboard antenna" -> U.FL connector for an external antenna
- R117 (10 k 0402, C25744) added
- DNP (hand-soldered): jacks J2 / J3 / J5 / J7, headers J4 / J6
- Test points, mounting hole and ENC1 excluded from the position file

### Schematic

- Page numbers in reading order: block diagram, power, trigger input, analog front end, ADC
  buffers, MCU, storage, audio, MIDI

### Known open items

- Hammond drawing (113.83 mm inside length) vs STEP model (115.0 mm): measure the box
- MIDI not on the board

## rev A

Tagged `rev-a`. First complete layout; not ordered.
