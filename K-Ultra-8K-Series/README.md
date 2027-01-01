# K Ultra 8K Series — Hardware Design Files

> Wireless K-series keyboards with 8K polling, ZMK open-source firmware, and Keychron Launcher customization.

Part of the [Keychron Keyboards Hardware Design](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design) repository.

## Available Models

| Model | Layout | Firmware | Firmware Source |
|---|---|---|---|
| [K2 Ultra 8K](./K2%20Ultra%208K/README.md) | 75% compact | ZMK / Keychron Launcher | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_k2_ultra_ansi) / [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_k2_ultra_iso) / [JIS](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_k2_ultra_jis) |
| [K3 Ultra 8K](./K3%20Ultra%208K/README.md) | 75% compact slim | ZMK / Keychron Launcher | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_k3_ultra_ansi) / [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_k3_ultra_iso) |
| [K5 Ultra 8K](./K5%20Ultra%208K/README.md) | 100% full-size slim | ZMK / Keychron Launcher | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_k5_ultra_ansi) / [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_k5_ultra_iso) |

## Open-Source Firmware

This series runs [Keychron ZMK Firmware](https://github.com/Keychron/zmk/tree/rtl8762g), Keychron's open-source ZMK firmware for the Ultra 8K boards. Use the **Firmware Source** links above to open the source code for each layout.

## Repository Contents

Files are published model by model: open a model page to see its **Downloads** table. The [Repository Inventory](../docs/repo-inventory.md) lists which models in this series have files and which are still waiting for an upload.

## Download Files

| File | Description | Format |
|---|---|---|
| **Full Model** | Complete assembled 3D model | STEP |
| **Bottom Case** | 3D CAD model of the bottom case | STEP |
| **Plate** | Switch mounting plate with cutout dimensions | DWG / PDF |
| **PCB** | PCB outline drawing | DWG |
| **3D Model** | Other 3D CAD parts | STEP |

## Opening the Files

| Format | Free Software | Commercial Software |
|---|---|---|
| `.stp` | FreeCAD, Onshape (browser) | Fusion 360, SolidWorks |
| `.dwg` | LibreCAD (limited), QCAD | AutoCAD, DraftSight |
| `.pdf` | Any PDF viewer | — |

## Directory Structure

```text
K-Ultra-8K-Series/
├── K2 Ultra 8K/
├── K3 Ultra 8K/
├── K5 Ultra 8K/
└── README.md
```

## License

This project is **source-available**. See the [LICENSE](../LICENSE) file for full terms.

## Links

- [Open Source Design Center](https://www.keychron.com/collections/keychron-open-source)
- [K Ultra 8K Series Firmware (ZMK)](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields)
- [Main Repository](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design)
