# Drum Trigger Module - hardware

KiCad 10 project for a two-input drum trigger module in a Hammond 1590BB pedal enclosure. Piezo
drum triggers in, sampled sound out, USB MIDI over USB-C, configured from a phone over Bluetooth LE.

![3D view, top](docs/images/01-3d-top.png)

**Status:** rev B, layout complete, not yet ordered. Changes per revision: [CHANGELOG.md](CHANGELOG.md).

## Specifications

| | |
|---|---|
| MCU | ESP32-S3-WROOM-1U-N8R2 (8 MB flash, 2 MB PSRAM, BLE 5, U.FL antenna) |
| Trigger inputs | 2 x 1/4" TRS, tip and ring each through an analog envelope channel (4 channels), ring also read as a DC switch |
| Audio out | PCM5102A I2S DAC, 2 x 1/4" TS switched jacks (stereo / mono by jack sense), 48 V phantom protected |
| Storage | 16 MB SPI NOR (sample cache), microSD (sample library) |
| USB | USB-C device: power (5 V only), USB MIDI, firmware update |
| Power | USB-C 5 V; +3V3 digital, +3.3VA for the DAC, +/-5VA for the analog front end (boost + inverter) |
| PCB | 106 x 83.9 mm (106.05 x 83.95 mm with the edge line), USB-C receptacle in the box wall, 4 layers (JLC04161H-7628, 1.6 mm), parts on top only |
| Enclosure | Hammond 1590BB |

## Schematic sheets

In schematic page order; numbers match the image files (1: [block diagram](docs/images/sch-01-block-diagram.png)). Trigger Input 2 repeats sheets 3 and 4.

| # | Sheet | Content |
|---|---|---|
| 2 | [Power](docs/images/sch-02-power.png) | USB-C input (P-FET VBUS soft start, TVS, USB ESD), AMS1117 +3V3, XC6206 +3.3VA, TPS65131 boost/inverter with 78L05 and RC filters for +/-5VA |
| 3 | [Trigger Input (x2)](docs/images/sch-03-trigger-input.png) | 1/4" TRS jack; ring DC path (1 M pull-up, 1 M series, BAV99 clamp, 1 nF) to a GPIO for switch-type pads |
| 4 | [Analog Frontend (x2, inside Trigger Input)](docs/images/sch-04-analog-frontend.png) | Per piezo channel: RF filter and 100 V AC coupling, precision rectifier, soft-knee diode compressor, full-wave combiner, peak-hold; LM324 on +/-5VA |
| 5 | [ADC Buffers](docs/images/sch-05-adc-buffers.png) | LM324 unity-gain buffers (single supply) and, at each ESP32 ADC pin, 10 k + BAV99 + 1 nF clamp with a 1 M offset pull-up |
| 6 | [MCU](docs/images/sch-06-mcu.png) | ESP32-S3 module, EN / BOOT / PAIR buttons, status LEDs, 2 x 3 programming header (ESP-Prog pinout) |
| 7 | [Storage](docs/images/sch-07-storage.png) | W25Q128 SPI NOR on its own bus, microSD with a P-FET power switch and card detect |
| 8 | [Audio](docs/images/sch-08-audio.png) | PCM5102A, output filter, per-leg phantom / ESD protection (100 R, bidirectional TVS, 2.2 uF 100 V DC block, 100 k bleed), jack sense, I2S test header |
| 9 | [MIDI](docs/images/sch-09-midi.png) | DIN MIDI IN / OUT / THRU on 3.5 mm TRS. **Not fitted on rev A or rev B:** parts are excluded from the board and the BOM |

## Images

| # | Image |
|---|---|
| 1 | [3D top](docs/images/01-3d-top.png) |
| 2 | [3D bottom](docs/images/02-3d-bottom.png) |
| 3 | [Top copper](docs/images/03-top-copper.png) |
| 4 | [In1 (GND)](docs/images/04-in1-gnd.png) |
| 5 | [In2 (power)](docs/images/05-in2-power.png) |
| 6 | [Bottom copper](docs/images/06-bottom-copper.png) |
| 7 | [Top silkscreen](docs/images/07-top-silkscreen.png) |
| 8 | [Bottom silkscreen](docs/images/08-bottom-silkscreen.png) |

Schematic: [PDF](docs/schematic.pdf), sheets as PNG in `docs/images/sch-*.png`.
All layers with reference designators: [PDF](docs/pcb-layers.pdf).

## Repository layout

```
hardware/                         one folder per KiCad project
  drum-trigger-module/            main board (open drum-trigger-module.kicad_pro)
    drum-trigger-module.pretty/   project footprints (also used by the encoder board)
  encoder-board/                  I2C encoder board behind the face (open encoder-board.kicad_pro)
    encoder-board.pretty/         its own footprints
  3dmodels/                       3D models shared by the projects (not committed, see 3dmodels/README.md)
docs/
  images/                         renders, layer plots, schematic sheets
  schematic.pdf, pcb-layers.pdf
```

## Working with the project

- **KiCad 10.0** or later. Library parts come from the standard KiCad libraries; schematic symbols
  are embedded in the schematic, footprints in the board.
- **3D models:** download them into `hardware/3dmodels/` as listed in
  [hardware/3dmodels/README.md](hardware/3dmodels/README.md).
- **Design rules:** `hardware/drum-trigger-module/drum-trigger-module.kicad_dru` holds the custom rules (net classes,
  JLCPCB 4-layer limits).
- **Images and PDFs in `docs/`** are plotted with `kicad-cli` from the project (layer plots with
  part values hidden on the fab layer, so only reference designators show).

## Manufacturing notes

- Fabrication and assembly: JLCPCB, 4-layer, JLC04161H-7628 stackup; part numbers in the `LCSC`
  symbol field.
- Hand-soldered (DNP in the BOM): the four 1/4" jacks (Neutrik, not stocked at JLC), the J4
  programming header and the J6 I2S header. U9 (ESP32-S3 module) is a Standard-PCBA-only part at
  JLC: order Economic PCBA with U9 not placed and solder it by hand (ground pad from below with hot
  air or a hotplate).
- JLC order number: no placeholder on the board; choose "Mark on PCB: Remove Mark" when ordering.
- Export BOM and placement files with "Exclude DNP" ticked.

## Licence

Hardware design files are licensed under the CERN Open Hardware Licence Version 2 - Strongly
Reciprocal ([CERN-OHL-S-2.0](LICENSE)).
