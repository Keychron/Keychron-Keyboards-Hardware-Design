# Project website

Source for the website that introduces this repository: [hardware.keychron.com](https://hardware.keychron.com). It is published with GitHub Pages by the `Deploy Site` workflow on every push to `main`.

## How it works

`build.py` reads the model pages through `docs/scripts/repo_inventory.py` and fills `template.html`. The numbers, the parts list, the model index and the firmware counts all come from the model pages, so the site follows the repository. Nobody needs to edit the site when a model is added or files are uploaded.

| File | What it holds |
|---|---|
| `template.html` | Page structure and all fixed wording |
| `styles.css` | Styling, including the dark theme |
| `app.js` | Search, filters and opening series in the model index |
| `build.py` | Fills the template and writes the finished site to `_site/` |
| `assets/` | Images used only by the site |

The site links to each model's page on GitHub. It does not link to the design files directly.

## Preview on your computer

```bash
python3 site/build.py
python3 -m http.server 8000 --directory _site
```

Then open `http://localhost:8000`. The `_site/` folder is build output and is not committed.

## Changing the site

- Wording and sections: edit `template.html`.
- Look: edit `styles.css`.
- The license summary on the page repeats the summary in the root `README.md`. Keep the two in step, and treat `LICENSE` as the source of truth.
