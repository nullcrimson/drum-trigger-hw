# Drum Trigger Module - hardware

KiCad 10 project for a two-input drum trigger module in a Hammond 1590BB pedal enclosure. Piezo
drum triggers in, sampled sound out, USB MIDI over USB-C, configured from a phone over Bluetooth LE.

![3D view, top](docs/images/01-3d-top.png)

**Status:** rev A, layout in progress (not yet ordered).

## Specifications

| | |
|---|---|
| MCU | ESP32-S3-WROOM-1U-N8R2 (8 MB flash, 2 MB PSRAM, BLE 5, U.FL antenna) |
| Trigger inputs | 2 x 1/4" TRS, tip and ring each through an analog envelope channel (4 channels), ring also read as a DC switch |
| Audio out | PCM5102A I2S DAC, 2 x 1/4" TS switched jacks (stereo / mono by jack sense), 48 V phantom protected |
| Storage | 16 MB SPI NOR (sample cache), microSD (sample library) |
| USB | USB-C device: power (5 V only), USB MIDI, firmware update |
| Power | USB-C 5 V; +3V3 digital, +3.3VA for the DAC, +/-5VA for the analog front end (boost + inverter) |
| PCB | 106 x 80 mm, 4 layers (JLC04161H-7628, 1.6 mm), parts on top only |
| Enclosure | Hammond 1590BB |

## Schematic sheets

| Sheet | Content |
|---|---|
| Power | USB-C input (PTC, TVS, USB ESD), AMS1117 +3V3, XC6206 +3.3VA, TPS65131 boost/inverter with 78L05 and RC filters for +/-5VA |
| Trigger Input (x2) | 1/4" TRS jack; ring DC path (1 M pull-up, 1 M series, BAV99 clamp, 1 nF) to a GPIO for switch-type pads |
| Analog Frontend (x2, inside Trigger Input) | Per piezo channel: RF filter and 100 V AC coupling, precision rectifier, soft-knee diode compressor, full-wave combiner, peak-hold; LM324 on +/-5VA |
| ADC Buffers | LM324 unity-gain buffers (single supply) and, at each ESP32 ADC pin, 10 k + BAV99 + 1 nF clamp with a 1 M offset pull-up |
| MCU | ESP32-S3 module, EN / BOOT / PAIR buttons, status LEDs, 2 x 3 programming header (ESP-Prog pinout) |
| Audio | PCM5102A, output filter, per-leg phantom / ESD protection (100 R, bidirectional TVS, 2.2 uF 100 V DC block, 100 k bleed), jack sense, I2S test header |
| Storage | W25Q128 SPI NOR on its own bus, microSD with a P-FET power switch and card detect |
| MIDI | DIN MIDI IN / OUT / THRU on 3.5 mm TRS. **Not fitted on rev A:** parts are excluded from the board and the BOM |

## Images

| | |
|---|---|
| [3D top](docs/images/01-3d-top.png) | [3D bottom](docs/images/08-3d-bottom.png) |
| [Top copper](docs/images/02-top-copper.png) | [In1 (GND)](docs/images/03-in1-gnd.png) |
| [In2 (power)](docs/images/04-in2-power.png) | [Bottom copper](docs/images/05-bottom-copper.png) |
| [Top silkscreen](docs/images/06-top-silkscreen.png) | [Bottom silkscreen](docs/images/07-bottom-silkscreen.png) |

Schematic: [PDF](docs/schematic.pdf), sheets as PNG in `docs/images/sch-*.png`.
All layers with reference designators: [PDF](docs/pcb-layers.pdf).

## Repository layout

```
hardware/                         KiCad project (open drum-trigger-module.kicad_pro)
  drum-trigger-module.pretty/     project footprints
  3dmodels/                       project 3D models (not committed, see 3dmodels/README.md)
docs/
  images/                         renders, layer plots, schematic sheets
  schematic.pdf, pcb-layers.pdf
tools/
  build_review.py                 regenerates docs/ from hardware/
```

## Working with the project

- **KiCad 10.0** or later. Library parts come from the standard KiCad libraries; schematic symbols
  are embedded in the schematic, footprints in the board.
- **3D models:** download them into `hardware/3dmodels/` as listed in
  [hardware/3dmodels/README.md](hardware/3dmodels/README.md).
- **Design rules:** `hardware/drum-trigger-module.kicad_dru` holds the custom rules (net classes,
  JLCPCB 4-layer limits).
- **Regenerate the images and PDFs:** `pip install pymupdf`, then `python tools/build_review.py`
  from the repo root (set `KICAD_BIN` if KiCad is not in `C:\Program Files\KiCad\10.0\bin`).

## Manufacturing notes

- Fabrication and assembly: JLCPCB, 4-layer, JLC04161H-7628 stackup; part numbers in the `LCSC`
  symbol field.
- Hand-soldered: the four 1/4" jacks (Neutrik, not stocked at LCSC) and the J4 programming header.
- JLC order number: reserved on the bottom silkscreen (`JLCJLCJLCJLC`); choose "Specify a location"
  when ordering.
- Export BOM and placement files with "Exclude DNP" ticked.

## Licence

Hardware design files are licensed under the CERN Open Hardware Licence Version 2 - Strongly
Reciprocal ([CERN-OHL-S-2.0](LICENSE)).
