# Contributing to Keychron Hardware Design

Thank you for contributing to Keychron's source-available hardware project! Whether you're fixing a tolerance, adding an ISO plate variant, or improving documentation, every contribution helps.

**Important:** This project is source-available. Original compatible accessories and add-ons are not subject to the commercial-use restriction in this license. By submitting a contribution, you agree that your contribution will be licensed under the same Keychron Source-Available License.

## Types of Contributions

### Bug Fixes / Corrections
- Dimensional errors in STEP models
- Incorrect screw hole positions or sizes
- Plate cutout misalignment for specific switch types
- Broken or corrupted files

### New Content
- ISO layout plate variants (currently missing)
- Alternative plate materials (FR4, POM, polycarbonate)
- Community case mods and accessories
- 3D printing profiles and slicing presets
- Additional keycap profile models

### Documentation
- Better file-format guides
- Improved 3D printing instructions
- Compatibility notes for specific CAD software

## File Standards

### Naming Convention

Recommended naming for new and updated files:
```
{Model}-{Variant}-{Component}-{Date}.{ext}
```
Many official files already follow this pattern, for example:
- `Q1-Top-Case.stp`
- `K8-Max-US-Aluminum-Plate-20240924.dwg`
- `V2-Max-US-Full-Model-20240812.stp`
- `Stabilizer-6.25u.stp`

Some existing official files use older naming styles, including underscores, lowercase prefixes, or `8k` directory casing. Those legacy names may remain in place for historical compatibility, but new contributions should not copy those exceptions.

For community contributions and new official uploads, use Title-Case with hyphens, matching the model prefix:
- `Q1-ISO-Plate.dxf`
- `K8-Max-POM-Plate.stp`
- `Q5-FR4-Plate.dxf`

### Formats
- **3D models:** STEP (.stp) preferred. IGES (.iges) accepted.
- **2D drawings:** DXF (.dxf) or DWG (.dwg). Include a PDF export for reference.
- **Units:** Millimeters (mm). Always.
- **Origin:** Center of the PCB footprint, top surface.

### Quality Checklist
Before submitting:
- [ ] File opens without errors in FreeCAD or Fusion 360
- [ ] Dimensions are in millimeters
- [ ] New or renamed files use the recommended hyphenated Title-Case convention above
- [ ] Model is watertight (for 3D-printable components)
- [ ] No proprietary software lock-in (no .f3d-only submissions)

## Where the Files Live

CAD files are hosted on Keychron's file server and linked from the **Downloads** table on each model page. They are not stored in this Git repository. A pull request can change the pages and guides, but it cannot add or replace a CAD file on the server.

## How to Submit

### Pages and documentation

1. **Fork** this repository
2. **Create a branch:** `git checkout -b docs/q1-readme-fix`
3. **Edit** the model page, series page, or guide
4. **Commit** with a clear message:
   ```
   fix(q1): correct the plate file description
   docs: add FreeCAD import guide
   ```
5. **Push** and open a **Pull Request**

You do not need to update the model counts, the badges, the model table on the front page, or `docs/repo-inventory.md`. They are rebuilt automatically from the model pages once a change is on `main`.

### CAD files

To report a problem with a file, or to propose a corrected file or a new variant:

1. Open an issue with the [Bug Report](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design/issues/new?template=bug-report.yml) or [File Request](https://github.com/Keychron/Keychron-Keyboards-Hardware-Design/issues/new?template=file-request.yml) form.
2. Name the model and the file, and include a screenshot or dimension comparison.
3. If you have a corrected or new file, attach it to the issue or link to it so the maintainers can review it.

Only the maintainers can upload files to the file server and add the download link to the model page.

## Code of Conduct

All contributors must follow our [Code of Conduct](CODE_OF_CONDUCT.md). Be respectful, constructive, and welcoming.
