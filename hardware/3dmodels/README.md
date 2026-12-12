# 3D models

The footprints in `../drum-trigger-module.pretty` load their 3D models from this folder
(`${KIPRJMOD}/../3dmodels/<file>.step`, shared by every project under hardware/). The STEP files are third-party models without a clear
redistribution licence, so they are **not committed** (see `.gitignore`). Download each one, save it
here under the file name below, and the 3D viewer and renders work as in `docs/images`.

| File name | Part | Source |
|---|---|---|
| `ESP32-S3-WROOM-1U.step` | ESP32-S3-WROOM-1U-N8R2 | LCSC C3013944, 3D model from the EasyEDA part page |
| `USB_C_Receptacle_HRO_TYPE-C-31-M-12.step` | HRO TYPE-C-31-M-12 | LCSC C165948, EasyEDA part page |
| `SW_Push_1P1T_XKB_TS-1187A.step` | XKB TS-1187A-B-A-B | LCSC C318884, EasyEDA part page |
| `VQFN-24-1EP_4x4mm_P0.5mm_EP2.45x2.45mm.step` | TPS65131RGER package | LCSC C87663, EasyEDA part page |
| `microSD_Hroparts_TF-01A.step` | Hroparts TF-01A | LCSC C91145, EasyEDA part page |
| `Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal.step` | Neutrik NMJ6HCD2 | neutrik.com product page (CAD download) |
| `Jack_6.35mm_Neutrik_NMJ4HCD2_Horizontal.step` | Neutrik NMJ4HCD2 | neutrik.com product page (CAD download) |
| `Enclosure_Hammond_1590BB.step` | Hammond 1590BB enclosure | hammfg.com 1590BB STEP, re-exported in FreeCAD with the board-relative transform baked in |
| `Enclosure_Hammond_1591XXGSBK.step` | Hammond 1591XXGSBK enclosure (box, lid, lid screws) | hammfg.com 1591XXGSBK STEP as machined (mechanical/variants/plastic-1591xx-spacers out/assembly_W.step, Enclosure group), board-relative transform baked in (lid toward the PCB bottom, PCB top 7.6 mm below the rim) |

The EasyEDA models can also be fetched with `easyeda2kicad --3d --lcsc_id=<LCSC number>`; rename the
result to the file name above.
