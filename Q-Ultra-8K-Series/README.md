# Q Ultra 8K Series — Hardware Design Files

> Premium wireless aluminum Q-series keyboards with 8K polling, ZMK open-source firmware, and room for future CAD releases across multiple layouts.

Part of the [Keychron Keyboards Hardware Design](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design) repository.

## Available Models

| Model | Layout | Size | Knob | Firmware | Firmware Source |
|---|---|---|---|---|---|
| [Q1 Ultra 8K](./Q1%20Ultra%208k/README.md) | 75% | Compact | Yes | ZMK | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q1_ultra_ansi) / [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q1_ultra_iso) / [JIS](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q1_ultra_jis) |
| [Q3 Ultra 8K](./Q3%20Ultra%208k/README.md) | TKL | 80% | Yes | ZMK | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q3_ultra_ansi) / [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q3_ultra_iso) / [JIS](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q3_ultra_jis) |
| [Q5 Ultra 8K](./Q5%20Ultra%208k/README.md) | 96% | Compact | Yes | ZMK | [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q5_ultra_iso) / [JIS](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q5_ultra_jis) |
| [Q6 Ultra 8K](./Q6%20Ultra%208k/README.md) | Full-size | 100% | Yes | ZMK | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q6_ultra_ansi) / [ISO](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q6_ultra_iso) / [JIS](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q6_ultra_jis) |
| [Q11 Ultra 8K](./Q11%20Ultra%208k/README.md) | Split | 75% | Yes | ZMK | — |
| [Q13 Ultra 8K](./Q13%20Ultra%208k/README.md) | 96% Alice | Alice | Yes | ZMK | [ANSI](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields/keychron_q13_ultra_ansi) |

## Open-Source Firmware

This series runs [Keychron ZMK Firmware](https://github.com/Keychron/zmk/tree/rtl8762g), Keychron's open-source ZMK firmware for the Ultra 8K boards. Use the **Firmware Source** links above to open the source code for each linked model and layout.

## Repository Contents

This series folder currently includes model folders for:

- [Q1 Ultra 8K](./Q1%20Ultra%208k/README.md)
- [Q3 Ultra 8K](./Q3%20Ultra%208k/README.md)
- [Q5 Ultra 8K](./Q5%20Ultra%208k/README.md)
- [Q6 Ultra 8K](./Q6%20Ultra%208k/README.md)
- [Q11 Ultra 8K](./Q11%20Ultra%208k/README.md)
- [Q13 Ultra 8K](./Q13%20Ultra%208k/README.md)

At the moment, the Q3 Ultra 8K folder includes published case, plate, PCB, and full-model files, the Q6 Ultra 8K folder includes published plate files, and the Q11 Ultra 8K folder includes published case, plate, PCB, and full-model files. The other model folders are ready for future `stp`, `dwg`, `dxf`, `pdf`, or related hardware uploads.

## Download Files

| File | Description | Format |
|---|---|---|
| **Plate** | Published switch mounting plate drawings | DWG / PDF |
| **Case / Full model / PCB** | Published enclosure, full assembly, and PCB references | STP / DWG / DXF / PDF |
| **Future CAD assets** | Placeholder folders ready for case, plate, or full-model releases | STP / DWG / DXF / PDF |

## Opening the Files

| Format | Free Software | Commercial Software |
|---|---|---|
| `.stp` | FreeCAD, Onshape | Fusion 360, SolidWorks |
| `.dwg` | LibreCAD (limited), QCAD | AutoCAD, DraftSight |
| `.dxf` | LibreCAD, QCAD | AutoCAD, DraftSight |
| `.pdf` | Any PDF viewer | — |

## Directory Structure

```text
Q-Ultra-8K-Series/
├── Q1 Ultra 8k/
├── Q3 Ultra 8k/
├── Q5 Ultra 8k/
├── Q6 Ultra 8k/
├── Q11 Ultra 8k/
├── Q13 Ultra 8k/
└── README.md
```

## License

This project is **source-available**. Personal and educational use is allowed, and commercial use is allowed for original compatible accessories within the limits of the license.

**You may not use these files to copy, manufacture, sell, or distribute Keychron keyboards or mice, or substantially similar products, and you may not use Keychron trademarks as your own branding.**

See the [LICENSE](../LICENSE) file for full terms.

## Links

- [Q Ultra 8K Collection](https://www.keychron.com/collections/q-ultra-8k-series)
- [Open Source Design Center](https://www.keychron.com/collections/keychron-open-source)
- [Q Ultra 8K Series Firmware (ZMK)](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields)
- [Main Repository](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design)
