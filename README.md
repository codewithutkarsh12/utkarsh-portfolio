# Utkarsh Bhosale — Portfolio V3.5

Personal portfolio for a BCA student at NMIET, Pune, exploring software engineering and applied AI.

## Portfolio sections

Home, About Me, Technical Skills, Projects, Case Studies, Open Source Evidence, Engineering Journey, Education, Credentials, Engineering Notes, Portfolio Guide and Contact. Includes the original EY/Microsoft AI Skills Passport certificate image, an enlarge dialog, embedded résumé and project evidence cards.

## Run locally

Open index.html directly or run `python -m http.server 8000` at the repository root. No Node dependencies. The static Vercel build copies index.html to dist.

## Verification

Run `python -m unittest test_browser test_release -v` with Python, Playwright and Chromium installed. CHROMIUM may override the executable path. QA-results.txt records 20 passing local browser tests, including certificate rendering, visibility without scroll animation, five responsive widths, motion, local guide and recruiter email draft. Browser tests use local HTML; release tests apply a CSP meta tag rather than navigating to the production server. Recompute the CSP hashes in vercel.json when changing inline CSS or JS.

## Evidence and limitations

- Project stacks are separate from personal proficiency; learning areas are marked.
- GitHub evidence images are profile project cards, not application screenshots; activity is a dated snapshot.
- Certificate image was recovered from the previously reviewed portfolio and checked against the original document; independent issuer validation remains pending.
- LinkedIn link ownership has not been independently verified.
- Engineering notes are drafts. The portfolio guide is rule-based, not a hosted LLM. Recruiter form prepares a mailto draft locally; it does not transmit or store data.
- No unapproved portrait or phone number, no analytics or contact backend.

## Contact

[GitHub](https://github.com/codewithutkarsh12) · [Email](mailto:bhosaleutkarsh3333@gmail.com)
