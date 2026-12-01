# Utkarsh Bhosale — Portfolio V2.1

Personal portfolio for a BCA student exploring software engineering and applied AI in Pune, India.

## Projects
- [AUTO Orchestrator](https://github.com/codewithutkarsh12/auto-orchestrator) — Python orchestration reference implementation.
- [CampusResolve AI](https://github.com/codewithutkarsh12/campusresolve-ai) — campus incident workflow prototype.
- [RepRise](https://github.com/codewithutkarsh12/DAILY-ONE-PUSHUP-INCREASE-) — native Android habit tracker.

## Run locally

Open `index.html` directly, or run from the repository root:

```sh
python -m http.server 8000
```

Visit http://localhost:8000. No Node packages or frontend framework required. The résumé is embedded as a PDF; contact email opens the visitor's mail client.

## Repository layout

| File | Purpose |
| --- | --- |
| index.html | Self-contained HTML, CSS, JavaScript, canvas motion and résumé |
| test_browser.py | Playwright browser regression suite |
| QA-results.txt | Recorded local browser test results |
| vercel.json | Static build and HTTP security headers |

## Test

With Python, Playwright and Chromium installed, run:

```sh
python -m unittest test_browser -v
```

Set the CHROMIUM environment variable if the Chromium executable is not at /usr/bin/chromium. On December 1, 2026, all 13 tests passed locally using the corrected repository layout, including responsive widths, navigation, motion, contact links and CSP hashes. Hosted behavior and third-party links require separate verification.

## Deploy on Vercel

Import this GitHub repository, select the Other framework preset, and use the root directory. The versioned vercel.json builds only index.html into dist and sets security headers. No environment variables or dependencies are required. Recompute CSP hashes whenever inline CSS or JavaScript changes.

## Limitations

LinkedIn URL is a candidate awaiting owner confirmation. AI Skills Passport certificate was reviewed; independent issuer validation remains pending. Project illustrations are conceptual rather than product screenshots. No analytics, contact backend, or formal employment claims. The portfolio uses a monogram instead of an unapproved profile photo.

## Contact

[GitHub](https://github.com/codewithutkarsh12) · [Email](mailto:bhosaleutkarsh3333@gmail.com)
