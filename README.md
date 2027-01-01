# Keychron Hardware Design

[![Models Uploaded](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Keychron/Keychron-Keyboards-Hardware-Design/main/.github/badges/model-count.json)](docs/repo-inventory.md)
[![Design Files](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Keychron/Keychron-Keyboards-Hardware-Design/main/.github/badges/file-count.json)](docs/repo-inventory.md)
[![Repo](https://img.shields.io/badge/repo-source--available-4c1)](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design)
[![Docs](https://img.shields.io/badge/docs-ready-brightgreen)](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design/tree/main/docs)
[![Star this repo](https://img.shields.io/badge/GitHub-Star%20this%20repo-black?logo=github)](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design)

Production-grade hardware design files for Keychron keyboards and mice.

Study real CAD. Remix plates and cases. Design compatible accessories. Learn from how real products are built.

> This project is source-available. Personal and educational use is allowed. Original compatible accessories and add-ons are not subject to the commercial-use restriction in this license, but you may not copy and sell Keychron keyboards or mice, and you may not use Keychron trademarks as your own branding.

![Keychron hardware design hero](docs/assets/hero-keychron-hardware-design.jpg)

## Latest Updates

- **2027-01-01:** The model table below and the [Repository Inventory](docs/repo-inventory.md) are now generated from the model pages and refreshed automatically, so they show which models have files today. Also corrected out-of-date status notes and broken links on model and series pages.
- **2027-01-01:** Linked 59 more model pages to their open-source firmware in [Keychron QMK](https://github.com/Keychron/qmk_firmware) and [Keychron ZMK](https://github.com/Keychron/zmk), covering the Q Max, K QMK, C Pro 8K, V 8K, B Pro, and K / Q / V Ultra 8K series among others.
- **2026-12-31:** Linked the Q HE 8K series and J2 HE 8K model pages to their open-source firmware, [Keychron MKF](https://github.com/Keychron/MKF).
- **2026-12-23:** Added Z6-87 Ultra 8K files.
- **2026-12-08:** Added more V3 files.
- **2026-11-23:** Added LSA Profile files.
- **2026-11-12:** Added more K1 Max files.
- **2026-11-10:** Added K1 SE files.
- **2026-10-15:** Added V4 QMK files.
- **2026-10-12:** Moved [Orca Echo](Special-Series/Orca/README.md) into [Special Series](Special-Series/README.md).
- **2026-10-12:** Added [Paw Key files](Special-Series/Paw%20Key/README.md#downloads).
- **2026-10-10:** Added J11 Ultra 8K files.
- **2026-10-10:** Added J6 Ultra 8K files.
- **2026-10-10:** Added J9 Ultra 8K files.
- **2026-10-08:** Added Orca Echo files.

<details>
<summary>Earlier updates (March–September 2026)</summary>

- **2026-09-29:** Added more Q3 HE 8K files.
- **2026-09-23:** Added more K5 QMK files.
- **2026-09-22:** Added J2 HE 8K files.
- **2026-09-18:** Added G9 HE mouse files.
- **2026-09-11:** Added K5 Ultra 8K files.
- **2026-09-03:** Added more Nape Pro files.
- **2026-09-02:** Added C1 files.
- **2026-08-26:** Added Q1 HE 8K files.
- **2026-08-13:** Added B2 Pro files.
- **2026-08-13:** Added B1 Pro files.
- **2026-08-13:** Added K2 Ultra 8K files.
- **2026-08-12:** Added J5 files.
- **2026-08-05:** Added more Q5 files.
- **2026-07-31:** Added BM22 files.
- **2026-07-30:** Added G5 files.
- **2026-07-29:** Added G3 and BM27 files.
- **2026-07-28:** Added G6 HE mouse files.
- **2026-07-27:** Added BM24 files.
- **2026-07-20:** Update links in Z11 Ultra 8K files.
- **2026-07-17:** Added more Q3 Ultra 8K and more Q6 Ultra 8K files.
- **2026-07-16:** Added K3 Ultra 8K files.
- **2026-07-10:** Added K3 HE files.
- **2026-07-09:** Added J2 files.
- **2026-06-24:** Update links in Q0 Plus files.
- **2026-06-17:** Added K9 Max files.
- **2026-06-16:** Added Z11 Ultra 8K files.
- **2026-06-05:** Added M4 Mod files by SlayCC.
- **2026-06-04:** Added V2 and more K6 HE files.
- **2026-06-02:** Added Q11 Ultra 8K files.
- **2026-05-26:** Added J7 files.
- **2026-05-19:** Added K3 files.
- **2026-05-18:** Added V3 Ultra 8K files.
- **2026-05-14:** Added K4 QMK files.
- **2026-05-08:** Added BM25 and more K3 Pro files.
- **2026-05-07:** Moved the download links for the files to the "Downloads section" of the "Readme file" within the corresponding product model folder. ** Added more K3 Pro files.
- **2026-04-29:** Added more K4 Pro and more K8 Pro files.
- **2026-04-28:** Added K6 HE, Q10 Max, Q60 Max, and Q65 Max files.
- **2026-04-27:** Added K8 files.
- **2026-04-24:** Added Q0 Max, Q5 Max, Q12 Max, Q13 Max, Q15 Max and K8 QMK files.
- **2026-04-22:** Added V3 and V3 8K files.
- **2026-04-21:** Added more K7 Pro files.
- **2026-04-17:** Added Q1 Max, Q8 Max and Q14 Max files.
- **2026-04-14:** Added more P6 Ultra 8K, K10 QMK and B6 Pro files.
- **2026-04-13:** Added P6 Ultra 8K, K2 QMK, K10 QMK files.
- **2026-04-12:** Added V1 8K, V3 8K, V5 8K, and V6 8K series folders and README pages.
- **2026-04-12:** Added V0 Ultra 8K, V1 Ultra 8K, V3 Ultra 8K, V5 Ultra 8K, V6 Ultra 8K, and V10 Ultra 8K series folders and README pages.
- **2026-04-12:** Added Q1 HE 8K, Q2 HE 8K, Q3 HE 8K, Q5 HE 8K, Q6 HE 8K, and Q16 HE 8K series folders and README pages.
- **2026-04-12:** Added Q1 Ultra 8K, Q3 Ultra 8K, Q5 Ultra 8K, and Q13 Ultra 8K series folders and README pages.
- **2026-04-11:** Added C3 Pro 8K, K4 HE, K8 HE, K2 QMK, Q0 HE, and Q12 HE.
- **2026-04-10:** Added more K0 Max files, Q12 HE and more Q6 Max files and more keycap profiles.
- **2026-04-09:** Added K10 HE, Q6 Max and K0 Max design files. Update: make the accessories not subject to licensing.
- **2026-04:** Added Q HE and mouse design files.
- **2026-03:** Expanded K Max coverage.

</details>

## Start Here

If you're new, begin with one of these paths:

- **Browse keyboard files**  
  Pick a series in [What's Inside](#whats-inside). Every model page lists its CAD downloads.

- **Browse mouse files**  
  Explore shell and full-model files for the M, G, and BM series and the Nape Pro in the [Mouse Series](Mice/README.md).

- **Open the files in CAD software**  
  Read the [File Format Guide](docs/file-format-guide.md) for STEP, DWG, DXF, and PDF compatibility.

- **Learn how to remix or modify a design**  
  Start with the [Getting Started Guide](docs/getting-started.md).

- **See which models have files**  
  Open the [Repository Inventory](docs/repo-inventory.md). It is rebuilt from the model pages on every update and lists the models still waiting for files.

- **Contribute fixes or improvements**  
  Read [Contributing](docs/CONTRIBUTING.md) for workflow, file standards, and submission rules.

- **Join the community**  
  Join the [Keychron Discord](https://discord.com/invite/HAYbRrTsjN) to share builds, ask questions, and help grow the hardware modding community.

- **Understand the license before building**  
  Read the [License FAQ](docs/license-faq.md).

## What You Can Do With This Repository

- Study real industrial design and hardware packaging files
- Create case, plate, and accessory remixes
- Inspect dimensions, structure, and component integration
- Build community mods and compatible add-ons
- Contribute documentation, corrections, and new variants that fit the license

## What's Inside

<!-- inventory:begin -->
<!-- The table and totals below are generated by docs/scripts/repo_inventory.py from the model pages and rebuilt on every push to main. Edits made here by hand are overwritten. -->

| Series | Type | Models | Components | Files |
|---|---|---|---|---:|
| **[B Pro Series](B-Pro-Series/README.md)** | Keyboard | [B1 Pro](B-Pro-Series/B1%20Pro/README.md), [B2 Pro](B-Pro-Series/B2%20Pro/README.md), [B6 Pro](B-Pro-Series/B6%20Pro/README.md) | Full Model, Top Case, Bottom Case, PCB | 14 |
| **[C Series](C-Series/README.md)** | Keyboard | [C1](C-Series/C1/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB | 7 |
| **[C Pro 8K Series](C-Pro-8K-Series/README.md)** | Keyboard | [C1 Pro 8K](C-Pro-8K-Series/C1%20Pro%208K/README.md) †, [C2 Pro 8K](C-Pro-8K-Series/C2%20Pro%208K/README.md) †, [C3 Pro 8K](C-Pro-8K-Series/C3%20Pro%208K/README.md) | Full Model, Top Case, Bottom Case, Plate, Stabilizer | 10 |
| **[J Series](J-Series/README.md)** | Keyboard | [J2](J-Series/J2/README.md), [J5](J-Series/J5/README.md), [J7](J-Series/J7/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB | 18 |
| **[J Ultra Series](J-Ultra-Series/README.md)** | Keyboard | [J6 Ultra](J-Ultra-Series/J6%20Ultra/README.md), [J9 Ultra](J-Ultra-Series/J9%20Ultra/README.md), [J11 Ultra](J-Ultra-Series/J11%20Ultra/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB | 18 |
| **[J HE 8K Series](J-HE-8K-Series/README.md)** | Hall Effect | [J2 HE 8K](J-HE-8K-Series/J2%20HE%208K/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB | 7 |
| **[Q Series](Q-Series/README.md)** | Keyboard | [Q0 Plus](Q-Series/Q0%20Plus/README.md), [Q1](Q-Series/Q1/README.md), [Q2](Q-Series/Q2/README.md), [Q3](Q-Series/Q3/README.md), [Q4](Q-Series/Q4/README.md), [Q5](Q-Series/Q5/README.md), [Q6](Q-Series/Q6/README.md), [Q7](Q-Series/Q7/README.md), [Q8](Q-Series/Q8/README.md), [Q9](Q-Series/Q9/README.md), [Q10](Q-Series/Q10/README.md), [Q11](Q-Series/Q11/README.md), [Q12](Q-Series/Q12/README.md), [Q60](Q-Series/Q60/README.md), [Q65](Q-Series/Q65/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB, Knob, Stabilizer, Keycap | 157 |
| **[Q Pro Series](Q-Pro-Series/README.md)** | Keyboard | [Q1 Pro](Q-Pro-Series/Q1%20Pro/README.md), [Q2 Pro](Q-Pro-Series/Q2%20Pro/README.md), [Q3 Pro](Q-Pro-Series/Q3%20Pro/README.md), [Q4 Pro](Q-Pro-Series/Q4%20Pro/README.md), [Q5 Pro](Q-Pro-Series/Q5%20Pro/README.md), [Q6 Pro](Q-Pro-Series/Q6%20Pro/README.md), [Q8 Pro](Q-Pro-Series/Q8%20Pro/README.md), [Q10 Pro](Q-Pro-Series/Q10%20Pro/README.md), [Q13 Pro](Q-Pro-Series/Q13%20Pro/README.md), [Q14 Pro](Q-Pro-Series/Q14%20Pro/README.md) | Full Model, Top Case, Bottom Case, Plate, Knob, Stabilizer | 86 |
| **[Q HE Series](Q-HE-Series/README.md)** | Hall Effect | [Q0 HE](Q-HE-Series/Q0%20HE/README.md), [Q1 HE](Q-HE-Series/Q1%20HE/README.md), [Q2 HE](Q-HE-Series/Q2%20HE/README.md) †, [Q3 HE](Q-HE-Series/Q3%20HE/README.md), [Q4 HE](Q-HE-Series/Q4%20HE/README.md) †, [Q5 HE](Q-HE-Series/Q5%20HE/README.md), [Q6 HE](Q-HE-Series/Q6%20HE/README.md), [Q12 HE](Q-HE-Series/Q12%20HE/README.md) | Full Model, Top Case, Bottom Case, Plate, Knob, Stabilizer, Keycap | 35 |
| **[Q HE 8K Series](Q-HE-8K-Series/README.md)** | Hall Effect | [Q1 HE 8K](Q-HE-8K-Series/Q1%20HE%208K/README.md), [Q2 HE 8K](Q-HE-8K-Series/Q2%20HE%208K/README.md) †, [Q3 HE 8K](Q-HE-8K-Series/Q3%20HE%208K/README.md), [Q5 HE 8K](Q-HE-8K-Series/Q5%20HE%208K/README.md) †, [Q6 HE 8K](Q-HE-8K-Series/Q6%20HE%208K/README.md) †, [Q16 HE 8K](Q-HE-8K-Series/Q16%20HE%208K/README.md) † | Full Model, Top Case, Bottom Case, Plate, PCB | 28 |
| **[Q Max Series](Q-Max-Series/README.md)** | Keyboard | [Q0 Max](Q-Max-Series/Q0%20Max/README.md), [Q1 Max](Q-Max-Series/Q1%20Max/README.md), [Q2 Max](Q-Max-Series/Q2%20Max/README.md), [Q3 Max](Q-Max-Series/Q3%20Max/README.md), [Q5 Max](Q-Max-Series/Q5%20Max/README.md), [Q6 Max](Q-Max-Series/Q6%20Max/README.md), [Q8 Max](Q-Max-Series/Q8%20Max/README.md), [Q10 Max](Q-Max-Series/Q10%20Max/README.md), [Q12 Max](Q-Max-Series/Q12%20Max/README.md), [Q13 Max](Q-Max-Series/Q13%20Max/README.md), [Q14 Max](Q-Max-Series/Q14%20Max/README.md), [Q15 Max](Q-Max-Series/Q15%20Max/README.md), [Q60 Max](Q-Max-Series/Q60%20Max/README.md), [Q65 Max](Q-Max-Series/Q65%20Max/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB, Stabilizer | 125 |
| **[Q Ultra 8K Series](Q-Ultra-8K-Series/README.md)** | Keyboard | [Q1 Ultra 8K](Q-Ultra-8K-Series/Q1%20Ultra%208k/README.md) †, [Q3 Ultra 8K](Q-Ultra-8K-Series/Q3%20Ultra%208k/README.md), [Q5 Ultra 8K](Q-Ultra-8K-Series/Q5%20Ultra%208k/README.md) †, [Q6 Ultra 8K](Q-Ultra-8K-Series/Q6%20Ultra%208k/README.md), [Q11 Ultra 8K](Q-Ultra-8K-Series/Q11%20Ultra%208k/README.md), [Q13 Ultra 8K](Q-Ultra-8K-Series/Q13%20Ultra%208k/README.md) † | Full Model, Top Case, Bottom Case, Case, Plate, PCB, Knob, Keycap | 35 |
| **[K Series](K-Series/README.md)** | Keyboard | [K3](K-Series/K3/README.md), [K8](K-Series/K8/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB, Keycap | 20 |
| **[K SE Series](K-SE-Series/README.md)** | Keyboard | [K1 SE](K-SE-Series/K1-SE/README.md) | Full Model, Top Case, Bottom Case, PCB | 7 |
| **[K Pro Series](K-Pro-Series/README.md)** | Keyboard | [K1 Pro](K-Pro-Series/K1%20Pro/README.md), [K2 Pro](K-Pro-Series/K2%20Pro/README.md), [K3 Pro](K-Pro-Series/K3%20Pro/README.md), [K4 Pro](K-Pro-Series/K4%20Pro/README.md), [K5 Pro](K-Pro-Series/K5%20Pro/README.md), [K6 Pro](K-Pro-Series/K6%20Pro/README.md), [K7 Pro](K-Pro-Series/K7%20Pro/README.md), [K8 Pro](K-Pro-Series/K8%20Pro/README.md), [K9 Pro](K-Pro-Series/K9%20Pro/README.md), [K10 Pro](K-Pro-Series/K10%20Pro/README.md), [K11 Pro](K-Pro-Series/K11%20Pro/README.md), [K12 Pro](K-Pro-Series/K12%20Pro/README.md), [K13 Pro](K-Pro-Series/K13%20Pro/README.md), [K14 Pro](K-Pro-Series/K14%20Pro/README.md), [K15 Pro](K-Pro-Series/K15%20Pro/README.md), [K17 Pro](K-Pro-Series/K17%20Pro/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB, Knob, Stabilizer, Keycap | 156 |
| **[K Max Series](K-Max-Series/README.md)** | Keyboard | [K0 Max](K-Max-Series/K0%20Max/README.md), [K1 Max](K-Max-Series/K1%20Max/README.md), [K2 Max](K-Max-Series/K2%20Max/README.md), [K3 Max](K-Max-Series/K3%20Max/README.md), [K4 Max](K-Max-Series/K4%20Max/README.md) †, [K5 Max](K-Max-Series/K5%20Max/README.md), [K7 Max](K-Max-Series/K7%20Max/README.md), [K8 Max](K-Max-Series/K8%20Max/README.md), [K9 Max](K-Max-Series/K9%20Max/README.md), [K10 Max](K-Max-Series/K10%20Max/README.md), [K11 Max](K-Max-Series/K11%20Max/README.md), [K13 Max](K-Max-Series/K13%20Max/README.md), [K15 Max](K-Max-Series/K15%20Max/README.md), [K17 Max](K-Max-Series/K17%20Max/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB, Knob, Stabilizer, Keycap | 142 |
| **[K Ultra 8K Series](K-Ultra-8K-Series/README.md)** | Keyboard | [K2 Ultra 8K](K-Ultra-8K-Series/K2%20Ultra%208K/README.md), [K3 Ultra 8K](K-Ultra-8K-Series/K3%20Ultra%208K/README.md), [K5 Ultra 8K](K-Ultra-8K-Series/K5%20Ultra%208K/README.md) | Full Model, Bottom Case, Plate, PCB, 3D Model | 21 |
| **[K HE Series](K-HE-Series/README.md)** | Hall Effect | [K2 HE](K-HE-Series/K2%20HE/README.md), [K3 HE](K-HE-Series/K3%20HE/README.md), [K4 HE](K-HE-Series/K4%20HE/README.md), [K6 HE](K-HE-Series/K6%20HE/README.md), [K8 HE](K-HE-Series/K8%20HE/README.md), [K10 HE](K-HE-Series/K10%20HE/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB, Stabilizer, Keycap, 3D Model | 58 |
| **[K QMK Series](K-QMK-Series/README.md)** | Keyboard | [K1 QMK](K-QMK-Series/K1%20QMK/README.md) †, [K2 QMK](K-QMK-Series/K2%20QMK/README.md), [K3 QMK](K-QMK-Series/K3%20QMK/README.md) †, [K4 QMK](K-QMK-Series/K4%20QMK/README.md), [K5 QMK](K-QMK-Series/K5%20QMK/README.md), [K8 QMK](K-QMK-Series/K8%20QMK/README.md), [K10 QMK](K-QMK-Series/K10%20QMK/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB, Stabilizer, Keycap | 39 |
| **[L Series](L-Series/README.md)** | Keyboard | [L1](L-Series/L1/README.md), [L3](L-Series/L3/README.md) | Full Model, Top Case, Bottom Case, Plate, Knob, Stabilizer | 16 |
| **[V QMK Series](V-QMK-Series/README.md)** | Keyboard | [V2](V-QMK-Series/V2/README.md), [V3](V-QMK-Series/V3/README.md), [V4](V-QMK-Series/V4/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB, Knob | 49 |
| **[V 8K Series](V-8K-Series/README.md)** | Keyboard | [V1 8K](V-8K-Series/V1%208K/README.md) †, [V3 8K](V-8K-Series/V3%208K/README.md), [V5 8K](V-8K-Series/V5%208K/README.md) †, [V6 8K](V-8K-Series/V6%208K/README.md) † | Full Model, Top Case, Bottom Case, Plate, PCB | 13 |
| **[V Ultra 8K Series](V-Ultra-8K-Series/README.md)** | Keyboard | [V0 Ultra 8K](V-Ultra-8K-Series/V0%20Ultra%208K/README.md) †, [V1 Ultra 8K](V-Ultra-8K-Series/V1%20Ultra%208K/README.md) †, [V3 Ultra 8K](V-Ultra-8K-Series/V3%20Ultra%208K/README.md), [V5 Ultra 8K](V-Ultra-8K-Series/V5%20Ultra%208K/README.md) †, [V6 Ultra 8K](V-Ultra-8K-Series/V6%20Ultra%208K/README.md) †, [V10 Ultra 8K](V-Ultra-8K-Series/V10%20Ultra%208K/README.md) † | Full Model, Top Case, Bottom Case, Plate, PCB | 7 |
| **[V Max Series](V-Max-Series/README.md)** | Keyboard | [V1 Max](V-Max-Series/V1%20Max/README.md), [V2 Max](V-Max-Series/V2%20Max/README.md), [V3 Max](V-Max-Series/V3%20Max/README.md), [V4 Max](V-Max-Series/V4%20Max/README.md), [V5 Max](V-Max-Series/V5%20Max/README.md), [V6 Max](V-Max-Series/V6%20Max/README.md), [V8 Max](V-Max-Series/V8%20Max/README.md), [V10 Max](V-Max-Series/V10%20Max/README.md) | Full Model, Top Case, Bottom Case, Plate, Knob, Stabilizer | 94 |
| **[P HE Series](P-HE-Series/README.md)** | Hall Effect | [P1 HE](P-HE-Series/P1%20HE/README.md), [P2 HE](P-HE-Series/P2%20HE/README.md) †, [P3 HE](P-HE-Series/P3%20HE/README.md) † | Full Model, Top Case, Bottom Case, Plate, Knob, Stabilizer, Keycap | 9 |
| **[P Ultra 8K Series](P-Ultra-8K-Series/README.md)** | Keyboard | [P6 Ultra 8K](P-Ultra-8K-Series/P6-Ultra-8K/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB, Keycap | 7 |
| **[Z Ultra 8K Series](Z-Ultra-8K-Series/README.md)** | Keyboard | [Z6-87 Ultra 8K](Z-Ultra-8K-Series/Z6-87%20Ultra%208K/README.md), [Z11 Ultra 8K](Z-Ultra-8K-Series/Z11%20Ultra%208K/README.md) | Full Model, Top Case, Bottom Case, Case, Plate, PCB | 14 |
| **[Special Series](Special-Series/README.md)** | Programmable Key / Split Keyboard | [Orca Echo](Special-Series/Orca/README.md), [Paw Key](Special-Series/Paw%20Key/README.md) | Full Model, Top Case, Bottom Case, Plate, PCB, 3D Model | 10 |
| **[Mouse Series](Mice/README.md)** | Mouse | [BM22](Mice/BM22/README.md), [BM24](Mice/BM24/README.md), [BM25](Mice/BM25/README.md), [BM27](Mice/BM27/README.md), [G1](Mice/G1/README.md), [G2](Mice/G2/README.md), [G3](Mice/G3/README.md), [G4](Mice/G4/README.md), [G5](Mice/G5/README.md), [G6 HE](Mice/G6%20HE/README.md), [G9 HE](Mice/G9%20HE/README.md), [M1](Mice/M1/README.md), [M2](Mice/M2/README.md), [M2 Mini](Mice/M2%20Mini/README.md), [M3](Mice/M3/README.md), [M3 Mini](Mice/M3%20Mini/README.md), [M4](Mice/M4/README.md), [M5](Mice/M5/README.md), [M6](Mice/M6/README.md), [M7](Mice/M7/README.md), [Nape Pro](Mice/Nape%20Pro/README.md) | 3D Model, PTFE Feet, Receiver, 2D Drawing | 33 |
| **[Keycap Profiles](Keycap%20Profiles/README.md)** | Keycap reference | [Cherry Profile](Keycap%20Profiles/Cherry%20Profile/README.md), [KSA Profile](Keycap%20Profiles/KSA%20Profile/README.md), [LSA Profile](Keycap%20Profiles/LSA%20Profile/README.md), [MDA Profile](Keycap%20Profiles/MDA%20Profile/README.md), [OEM Profile](Keycap%20Profiles/OEM%20Profile/README.md), [OSA Profile](Keycap%20Profiles/OSA%20Profile/README.md) | 3D Model, Keycap | 6 |

† Model page is published; CAD files have not been uploaded yet.

**174 device models, 150 with published CAD files. 1,241 design files. Source-available. Accessory-friendly.**
<!-- inventory:end -->

![Keychron keyboards structure design](docs/assets/keychron-keyboards-structures.webp)

## Paw Key

[Keychron Big Kitty Paw Key hardware files](Special-Series/Paw%20Key/README.md) are now available in the Special Series.

![Keychron Big Kitty Paw Key](https://cdn.shopify.com/s/files/1/0059/0630/1017/files/Keychron-Big-Kitty-Paw-Key-1_8dad18f7-05b4-4f71-aca1-800e5e88b7ae.jpg?v=1755828007)

[Download Paw Key 3D CAD model (.stp)](http://www.keychron.co:34568/keychron-github-assets/Keychron-Keyboards-Hardware-Design/Special-Series/Paw%20Key/paw%20luncher-20250805.stp)

## Directory Structure

Every series has its own folder, and every model has a folder inside its series:

```
<Series>/                 — for example Q-Max-Series/
  README.md               — series overview and model table
  <Model>/                — for example Q1 Max/
    README.md             — product reference, firmware link, and the Downloads table for that model
docs/
  getting-started.md      — first-stop guide for browsing and remixing
  file-format-guide.md    — how to open and edit STEP, DWG, DXF, and PDF files
  3d-printing-guide.md    — practical printing guidance for compatible parts
  license-faq.md          — plain-language summary of the license
  CONTRIBUTING.md         — contribution workflow and file standards
  CODE_OF_CONDUCT.md      — community participation guidelines
  repo-inventory.md       — generated list of every model and the files it offers
  scripts/
    repo_inventory.py     — rebuilds the inventory, the badges, and the model table above
```

The CAD files themselves are hosted on Keychron's file server and linked from the **Downloads** table on each model page. They are not stored in this Git repository, so cloning it does not download them.

## Why This Matters

Making production hardware files available is a meaningful contribution to the broader hardware and keyboard community.

- It lowers the barrier to entry by giving hobbyists, students, and engineers real STEP and DXF files they can study, remix, and build from instead of starting from zero.
- It expands what customization can mean. With access to case, plate, and component designs, the community can explore deeper hardware changes, new materials, structural tweaks, and original variations.
- It offers real educational value. These are production-level designs, so people can learn from actual decisions around mounting systems, tolerances, and component integration.
- It helps the ecosystem grow by enabling compatible accessories, modifications, and personal projects that build around existing designs.
- It also reflects trust and transparency. Sharing internal design files signals confidence in the products and supports users as creators, not just customers.

The license is designed to support the ecosystem around Keychron products while still protecting Keychron's core hardware business. In practice, original compatible accessories and add-ons are not subject to the commercial-use restriction in this license, but copying and selling Keychron keyboards or mice, or trading on Keychron trademarks, is not allowed.

## Contributing

**Ways to contribute:**
- Fix dimensional errors or tolerances in existing models
- Add ISO layout plate variants
- Improve documentation and guides
- Report issues with downloaded files

**Note:** This project is source-available. Original compatible accessories and add-ons are not subject to the commercial-use restriction in this license. By contributing, you agree your work falls under the same license.

## License

This project is **source-available**. The files may be used for personal and educational work. Original compatible accessories and add-ons are not subject to the commercial-use restriction in this license.

**You may not use these files to copy, manufacture, sell, or distribute Keychron keyboards or mice, or substantially similar products, and you may not use Keychron trademarks as your own branding.**

See the [LICENSE](LICENSE) file for full terms.

## Links

- [Keychron Website](https://www.keychron.com)
- [Keychron Discord Community](https://discord.com/invite/HAYbRrTsjN)
- [Keychron Firmware (QMK, main branch)](https://github.com/Keychron/qmk_firmware/tree/master/keyboards/keychron)
- [Keychron Firmware (Bluetooth boards)](https://github.com/Keychron/qmk_firmware/tree/bluetooth_playground/keyboards/keychron)
- [Keychron Firmware (2.4 GHz wireless boards)](https://github.com/Keychron/qmk_firmware/tree/wireless_playground/keyboards/keychron)
- [Keychron Firmware (Hall Effect boards)](https://github.com/Keychron/qmk_firmware/tree/hall_effect_playground/keyboards/keychron)
- [Keychron Firmware (QMK, default branch `2025q3`)](https://github.com/Keychron/qmk_firmware/tree/2025q3/keyboards/keychron)
- [Keychron Firmware (ZMK)](https://github.com/Keychron/zmk)
- [Keychron Firmware (ZMK, Ultra 8K boards)](https://github.com/Keychron/zmk/tree/rtl8762g/app/boards/shields)
- [Keychron Firmware (ZMK, B Pro boards)](https://github.com/Keychron/zmk/tree/keychron_bpro/app/boards/shields/keychron)
- [Keychron Firmware (MKF, magnetic switch 8K boards)](https://github.com/Keychron/MKF)
- [Open source gaming mouse firmware (ZGM)](https://zgm.gg/)

---

*Built by [Keychron](https://www.keychron.com) — source-available hardware design files for the community.*
