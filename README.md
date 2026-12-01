# Utkarsh — Portfolio Pro Max V2

Separate local build. V1 preserved. No GitHub modification, push, deployment, plugin installation or paid service.

## Preview
Open public/index.html directly in a browser, or serve `public/` using `python -m http.server 8000 --directory public` from the project folder. The single HTML embeds the résumé PDF so downloads work offline. `public/Utkarsh-Bhosale-Resume.pdf` is also supplied separately. The email action opens the visitor's mail client; there is no contact backend, tracking or form storage.

## Build choices and sources
- RepRise: https://github.com/codewithutkarsh12/DAILY-ONE-PUSHUP-INCREASE-/blob/main/README.md
- AUTO: https://github.com/codewithutkarsh12/auto-orchestrator/blob/main/README.md
- CampusResolve: https://github.com/codewithutkarsh12/campusresolve-ai/blob/main/README.md
- Profile information: https://github.com/codewithutkarsh12/codewithutkarsh12/blob/main/README.md plus existing user résumé and AI Skills Passport certificate in the user's Library. Contact email from résumé; phone omitted intentionally. Review before public release.
- Issuer verification not completed; the existing certificate document was reviewed. No actual photo or verified LinkedIn URL found; monogram remains. Illustrations are not real product screenshots.
- Motion research: https://github.com/greensock/GSAP (free, custom license), https://motion.dev/docs/gsap-vs-motion (MIT), Three.js (MIT). Native CSS and projected Canvas 3D chosen instead for zero installs and offline execution; libraries not bundled or benchmarked against custom code. Reference website remained inaccessible.

## Architecture and future upgrades
Single portable HTML with separate CSS and JS blocks. Native scroll-driven scene transforms, pointer illumination, a sphere-to-torus morph, animated workflow diagrams and reduced-motion support. Future upgrades can replace the motion engine or add authentic project screenshots, an approved photo and additional verified credentials. Recompute CSP hashes after changing inline script or style. Vercel static deployment config is included; GitHub Pages can also serve `public/` but does not enforce Vercel-specific headers. Hosted deployment not tested.

## QA
Run `python -m unittest discover -s tests -v` with an existing Playwright and Chromium installation. `CHROMIUM` can override the executable path. 12 tests, including five viewport widths, check rendered HTML via Chromium `set_content`, no remote requests, navigation, filtering, motion controls, case studies, credentials, embedded résumé and static CSP hashes. Tests do not exercise external URLs, Android builds, issuer verification, mail client, real deployed HTTP headers, Lighthouse, Safari or Firefox. See QA-results.txt. No claim of comprehensive security or production readiness.

## V2.1
Contact icons and LinkedIn candidate URL added; focus tile and local preview footer removed. LinkedIn ownership needs creator confirmation before publication. 13 browser tests passed.
