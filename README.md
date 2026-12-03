# Ideal Innovation House

The IIH website is a static site served by GitHub Pages from the `docs/` directory on `main`.

Run `python3 source/build.py` after editing the content, templates, or asset mappings in `source/`. Commit the updated HTML together with those changes. Styles, scripts, fonts, and images live directly in `docs/`.

To preview the site locally, run `python3 -m http.server 8000 --directory docs` and open `http://localhost:8000/`.
