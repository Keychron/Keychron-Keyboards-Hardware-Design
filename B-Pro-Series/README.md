# B Pro Series — Hardware Design Files

> Ultra-slim wireless keyboards with 2.4 GHz, Bluetooth, and wired connectivity, ZMK open-source firmware, and Keychron Launcher customization.

Part of the [Keychron Keyboards Hardware Design](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design) repository.

## Available Models

| Model | Layout | Firmware | Firmware Source |
|---|---|---|---|
| [B1 Pro](./B1%20Pro/README.md) | 75% | Keychron Launcher / ZMK | [`b1`](https://github.com/Keychron/zmk/tree/keychron_bpro/app/boards/shields/keychron/b1) / [`b1n`](https://github.com/Keychron/zmk/tree/keychron_bpro/app/boards/shields/keychron/b1n) |
| [B2 Pro](./B2%20Pro/README.md) | 96% | Keychron Launcher / ZMK | [`b2`](https://github.com/Keychron/zmk/tree/keychron_bpro/app/boards/shields/keychron/b2) / [`b2n`](https://github.com/Keychron/zmk/tree/keychron_bpro/app/boards/shields/keychron/b2n) |
| [B6 Pro](./B6%20Pro/README.md) | 100% / full size | Keychron Launcher / ZMK | [`b6`](https://github.com/Keychron/zmk/tree/keychron_bpro/app/boards/shields/keychron/b6) / [`b6n`](https://github.com/Keychron/zmk/tree/keychron_bpro/app/boards/shields/keychron/b6n) |

## Open-Source Firmware

This series runs [Keychron ZMK Firmware](https://github.com/Keychron/zmk/tree/keychron_bpro), Keychron's open-source ZMK firmware for the B Pro boards. Use the **Firmware Source** links above to open the source code for each model.

## Repository Contents

Files are published model by model: open a model page to see its **Downloads** table. The [Repository Inventory](../docs/repo-inventory.md) lists which models in this series have files and which are still waiting for an upload.

## Download Files

| File | Description | Format |
|---|---|---|
| **Full Model** | Complete assembled 3D model | STEP / ZIP |
| **Top Case** | 3D CAD model of the top case | STEP |
| **Bottom Case** | 3D CAD model of the bottom case | STEP |
| **PCB** | PCB outline drawing | DWG |

## Opening the Files

| Format | Free Software | Commercial Software |
|---|---|---|
| `.stp` | FreeCAD, Onshape (browser) | Fusion 360, SolidWorks |
| `.dwg` | LibreCAD (limited), QCAD | AutoCAD, DraftSight |

## Directory Structure

```text
B-Pro-Series/
├── B1 Pro/
├── B2 Pro/
├── B6 Pro/
└── README.md
```

## License

This project is **source-available**. See the [LICENSE](../LICENSE) file for full terms.

## Links

- [Open Source Design Center](https://www.keychron.com/collections/keychron-open-source)
- [B Pro Series Firmware (ZMK)](https://github.com/Keychron/zmk/tree/keychron_bpro/app/boards/shields/keychron)
- [Main Repository](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design)
