# Rongduo Han · Personal website

Bilingual academic and engineering homepage, published at https://a12910.github.io/.

## Local preview

Run `python3 -m http.server 8765` in this folder, then open http://localhost:8765/.

## Edit

- `index.html`: biography, research, publications, experience, projects, education.
- Each translated text uses adjacent `lang="en"` and `lang="zh-CN"` spans.
- `styles.css`: responsive layout and print styling.
- `main.js`: language switch, local preference, `?lang=en` / `?lang=zh` URLs.
- No framework, build step, third-party scripts, analytics, or remote fonts.

## GitHub Pages

Publish the root of the `main` branch in repository **a12910/a12910.github.io** using Settings → Pages → Deploy from a branch. Keep `.nojekyll` in the root.

Only this directory is intended for publication; source CVs, private backups and contact phone numbers are excluded.

## Publication archive and portrait

`publications.html` contains 26 public publications, accepted papers, reports and protocols, grouped by field. Unconfirmed submissions are omitted. First and co-first authored works have the `first-author` class. The portrait uses CSS cropping of the supplied original in `assets/`; adjust `.profile-photo img` to change the visible crop. Language choice is carried between the home and archive pages.

## Publication authors

Author names and source references are maintained in `data/publication-authors.json`. After editing them, run `python3 scripts/update_publication_authors.py` to update both static pages. Rongduo Han is bold in author lists. JoyAI-LLM is listed as a contributor-only technical report without an author list.
