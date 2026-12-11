# Utkarsh Bhosale — Portfolio V4 candidate

Local candidate based on b2fca338aa1471a5592dc8010558a41208c72469. Release is NO-GO until browser and performance gates pass. No production deployment or remote repository change was made.

## Run

```sh
python3 build.py
python3 serve.py
```

Open http://127.0.0.1:8000. The server binds loopback only and serves the public build with configured security headers.

## Verify

```sh
node --test tests/guide.test.cjs
node --check assets/site.js
node --check assets/contact.js
python3 build.py
python3 -m unittest discover -s tests -p 'test_static.py' -v
python3 -m unittest test_release -v
python3 -m unittest test_browser -v
```

Browser tests require an existing Playwright installation and sandbox-enabled matching Chromium. They never install dependencies or disable the sandbox. Set PLAYWRIGHT_BROWSERS_PATH for an approved task-local browser, or CHROMIUM for an already approved executable. The browser gate intentionally fails when no browser is available.

## Architecture

- index.html: crawlable content, accessible native controls and accurate structured data.
- assets/site.css: consolidated original editorial design and responsive rules.
- assets/guide.js: pure local response function shared with Node regression tests.
- assets/site.js: progressive navigation, filtering, reduced-motion control and finite reveals.
- assets/contact.js: local email draft and certificate dialog.
- assets/: extracted original documents, project-card images and social preview. The original certificate and résumé bytes are preserved.
- build.py: public-file allowlist; excludes tests, reports and repository metadata.
- serve.py: loopback preview with real response headers.
- .github/workflows/verify.yml: proposed static/HTTP CI, pinned checkout action; not remotely executed.

No framework, npm runtime dependencies, backend, analytics, external fonts or third-party scripts. The guide is rule-based, not an LLM. Project technologies are not personal proficiency claims. Additional project and upstream contribution statuses are dated snapshots.

Full scope, evidence, limitations and capability ledger: docs/V4_REPORT.md.
