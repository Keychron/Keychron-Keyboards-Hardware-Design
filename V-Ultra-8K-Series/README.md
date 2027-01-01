# V Ultra 8K Series — Hardware Design Files

> Wireless V-series keyboards and numpad with 8K polling, 256 kHz single-key scanning, and folders ready for future CAD releases.

Part of the [Keychron Keyboards Hardware Design](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design) repository.

## Available Models

| Model | Layout | Size | Knob | Firmware | Firmware Source |
|---|---|---|---|---|---|
| [V0 Ultra 8K](./V0%20Ultra%208K/README.md) | Numpad | Compact | Yes | ZMK | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v0_ultra_ansi) |
| [V1 Ultra 8K](./V1%20Ultra%208K/README.md) | 75% | Compact | Yes | ZMK | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v1_ultra_ansi) / [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v1_ultra_iso) / [JIS](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v1_ultra_jis) |
| [V3 Ultra 8K](./V3%20Ultra%208K/README.md) | 80% | TKL | Yes | ZMK | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v3_ultra_ansi) / [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v3_ultra_iso) / [JIS](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v3_ultra_jis) |
| [V5 Ultra 8K](./V5%20Ultra%208K/README.md) | 96% | Compact | Yes | ZMK | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v5_ultra_ansi) / [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v5_ultra_iso) / [JIS](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v5_ultra_jis) |
| [V6 Ultra 8K](./V6%20Ultra%208K/README.md) | 100% | Full-size | Yes | ZMK | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v6_ultra_ansi) / [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v6_ultra_iso) / [JIS](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v6_ultra_jis) |
| [V10 Ultra 8K](./V10%20Ultra%208K/README.md) | 75% Alice | Alice | Yes | ZMK | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_v10_ultra_ansi) |

## Open-Source Firmware

This series runs [Keychron ZMK Firmware](https://github.com/Keychron/zmk/tree/rtl8762g), Keychron's open-source ZMK firmware for the Ultra 8K boards. Use the **Firmware Source** links above to open the source code for each linked model and layout.

## Repository Contents

This series folder currently includes model folders for:

- [V0 Ultra 8K](./V0%20Ultra%208K/README.md)
- [V1 Ultra 8K](./V1%20Ultra%208K/README.md)
- [V3 Ultra 8K](./V3%20Ultra%208K/README.md)
- [V5 Ultra 8K](./V5%20Ultra%208K/README.md)
- [V6 Ultra 8K](./V6%20Ultra%208K/README.md)
- [V10 Ultra 8K](./V10%20Ultra%208K/README.md)

Files are published model by model: open a model page to see its **Downloads** table. The [Repository Inventory](../docs/repo-inventory.md) lists which models in this series have files and which are still waiting for an upload.

## Download Files

| File | Description | Format |
|---|---|---|
| **Published CAD files** | Case, plate, PCB, and full-model files on the model pages that list downloads | STP / DWG / DXF / PDF |
| **Future CAD assets** | Model pages still waiting for case, plate, or full-model releases | STP / DWG / DXF / PDF |

## Opening the Files

| Format | Free Software | Commercial Software |
|---|---|---|
| `.stp` | FreeCAD, Onshape | Fusion 360, SolidWorks |
| `.dwg` | LibreCAD (limited), QCAD | AutoCAD, DraftSight |
| `.dxf` | LibreCAD, QCAD | AutoCAD, DraftSight |
| `.pdf` | Any PDF viewer | — |

## Directory Structure

```text
V-Ultra-8K-Series/
├── V0 Ultra 8K/
├── V1 Ultra 8K/
├── V3 Ultra 8K/
├── V5 Ultra 8K/
├── V6 Ultra 8K/
├── V10 Ultra 8K/
└── README.md
```

## License

This project is **source-available**. Personal and educational use is allowed, and commercial use is allowed for original compatible accessories within the limits of the license.

**You may not use these files to copy, manufacture, sell, or distribute Keychron keyboards or mice, or substantially similar products, and you may not use Keychron trademarks as your own branding.**

See the [LICENSE](../LICENSE) file for full terms.

## Links

- [V Ultra 8K Collection](https://www.keychron.com/collections/v-ultra-8k-series)
- [Open Source Design Center](https://www.keychron.com/collections/keychron-open-source)
- [V Ultra 8K Series Firmware (ZMK)](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields)
- [Main Repository](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design)
