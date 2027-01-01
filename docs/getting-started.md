# Getting Started Guide

This guide is for anyone opening the repository for the first time and wanting a simple path into the files.

## 1. Pick a Product Family

Start by choosing the kind of hardware you want to explore:
- A keyboard series folder such as `Q-Series/`, `Q-Max-Series/`, `K-Pro-Series/`, or `V-Max-Series/`. The [model table on the front page](../README.md#whats-inside) lists every series and model.
- `Mice/` for mouse shell and full-model files
- `Keycap Profiles/` for reference pages about profile shapes and naming, each with a profile model download

Every model folder holds a `README.md` with a **Downloads** table. The CAD files are hosted on Keychron's file server and linked from that table. They are not stored in this Git repository, so cloning or downloading the repository does not fetch them.

If a download link does not open when you click it, copy the link and paste it into your browser's address bar.

Some model pages do not have files yet. The [Repository Inventory](repo-inventory.md) lists which models have files and which are still waiting for an upload.

If you want actual keycap STEP files, open a model page that lists them, such as:
- `K-Pro-Series/K8 Pro/` for `K8-Pro-Keycap.stp`
- `K-Max-Series/K8 Max/` for `K8-Max-Keycap.stp`
- `K-HE-Series/K2 HE/` for Cherry-profile and OSA keycap STEP files

If you are just browsing, start with a single model instead of the whole repository.

## 2. Open the Reference Files First

Before changing anything, inspect what is already there:
- Open PDFs or drawing sheets for reference
- Open STEP files for the 3D model
- Open DXF files for flat plate geometry

If you are unsure which tool to use, read the [File Format Guide](file-format-guide.md).

## 3. Decide What You Want To Do

Typical use cases include:
- Studying how a production design is built
- Measuring dimensions for compatible accessories
- Remixing a case or plate for personal use
- Learning how real keyboard and mouse parts are structured

## 4. Make a Safe Copy Before Editing

Before changing any source file:
- Duplicate the original file locally
- Keep the original filename intact for reference
- Save your modified version with a clear suffix such as `-remix`, `-prototype`, or `-personal`

## 5. Check Units and Alignment

When importing or editing files:
- Confirm whether the file is using millimeters
- Check top, front, and side orientation
- Verify thicknesses, screw locations, and key cutouts before exporting anything
- Re-measure critical dimensions after converting between formats

## 6. Start Small

Good beginner projects include:
- Reviewing one plate DXF and understanding its cutouts
- Inspecting a case STEP model and identifying mounting points
- Creating an accessory that references an existing model
- Comparing two related models to see how the structure changes

## 7. Respect the License

This repository is source-available, not open source for unrestricted commercial copying.

You may use the files for:
- Personal learning
- Educational study
- Remixing and experimentation
- Commercial compatible accessories that do not copy a Keychron keyboard or mouse

You may not use the files to copy, manufacture, or sell Keychron keyboards or mice, or substantially similar products. You also may not use Keychron trademarks or branding except for factual compatibility references.

For a plain-language summary, read the [License FAQ](license-faq.md).

## 8. Contribute Back If You Improve Something

Helpful contributions include:
- Fixing documentation issues
- Reporting missing or broken files
- Suggesting clearer naming or navigation
- Sharing improvements that fit the repository rules

If you plan to contribute, follow the repository contribution guidance.
