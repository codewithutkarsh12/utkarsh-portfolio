# Utkarsh Bhosale — V6.5 / Light Edition

Light-only candidate based on V6.4. Removes the appearance switcher and OS/persisted theme selection. Soft circular project, skill, update and brand icon containers retain their original glyphs and motion. Preserves six projects, keyword highlights, contact, navigation, guide, chapter rail, reduced-motion support and conceptual depth exhibit. Latest-project link remains unverified. No new dependencies.

## Run locally

```sh
python3 build.py
python3 serve.py
```

Open http://127.0.0.1:8000 in an authorized browser. For offline preview, open the separately delivered single-file HTML in Chrome or Edge (not deployment source).

## Verification

```sh
node --test tests/*.test.cjs
node --check assets/depth.js
node --check assets/atlas.js
python3 build.py
python3 -m unittest discover -s tests -p 'test_*static.py' -v
python3 -m unittest test_release -v
python3 -m unittest test_browser test_motion test_brand -v
```

Use an existing approved sandbox-enabled browser and Playwright for the browser gate. Current evidence: docs/V65_REPORT.md. Fresh browser checks are blocked by this environment; production verification remains pending. Historical logs are not V6.5 results.
