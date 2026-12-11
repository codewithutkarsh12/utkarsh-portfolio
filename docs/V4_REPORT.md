# Portfolio V4 — implementation and release report

11 December 2026, Asia/Kolkata

## 1. Executive verdict

Local V4 candidate implemented. NO-GO for release: candidate browser rendering, six-width responsive verification, rendered accessibility, Lighthouse and real interaction performance remain blocked. No commit, push, merge or deployment occurred; production remains unchanged. INR 0 additional spending.

Repository: https://github.com/codewithutkarsh12/utkarsh-portfolio
Local branch: local/portfolio-v4
Preserved baseline HEAD: b2fca338aa1471a5592dc8010558a41208c72469
Baseline HTML SHA-256: 91af0382f19fd2a7c436e49cb02617a4405c71681781a1dc31adf030eb79fa62

Production GET returned HTTP 200 and byte-for-byte matched baseline Git HTML. Its strict CSP, nosniff, no-referrer, frame denial, permissions policy and HSTS were observed. A cloud-browser viewport capture showed the existing dark/gold sphere design; this does not verify V4. No after screenshot was fabricated.

## 2. Confirmed bugs and fixes

| Finding | Change | Evidence |
|---|---|---|
| AI Skills Passport routed to generic skills | Specific credential intent precedes broad skills | Regression test |
| Programming languages routed to spoken languages | Separate programming, spoken and ambiguous questions | Regression tests |
| GitHub unanswered | Dedicated profile/repository answer | Regression tests |
| keyboard/money matched EY; automatic matched AUTO | Word-bounded matching | Baseline failures reproduced and fixed |
| Project plus programming term routed to generic skills | Explicit named project precedes generic technology | Independent reviewer identified; 3 added regressions |
| Duplicate embedded certificate/résumé | One shared file per original byte sequence | Asset integrity tests |
| Large single-file HTML and stacked CSS editions | External CSS and three focused JS files | Source inspection and syntax checks |
| Fake HTTP test path using set_content | Real loopback navigation infrastructure and actual HTTP tests | 5 HTTP tests pass |
| Browser tests disabled sandbox | Require chromium_sandbox=True; no fallback | Browser setup fails closed |
| Missing SEO files/metadata | Canonical, OG/Twitter, social PNG, ProfilePage/Person, robots/sitemap | Static contracts pass |
| No CI workflow | Least-privilege static/HTTP workflow with pinned checkout | Configuration only; not remotely executed |
| Own commits labelled open-source evidence | Separate personal-project evidence and upstream contribution timeline | Fresh GitHub research |
| Unconditional decorative canvas/observers | Removed sphere, guarded enhancements | Source review |

Baseline guide suite: 6 passes, 5 failures. Final guide suite: 22 passes. Additional cases cover ambiguous languages, empty input, case normalization and named-project intent precedence. This is deterministic behavior verification, not LLM evaluation.

## 3. Before and after

| Area | Baseline observed/source | V4 implemented, not visually verified |
|---|---|---|
| Identity | Dark/gold, large name and rotating dotted sphere | Warm ivory, ink, vermilion, serif name and linked engineering map |
| Projects | Repeated three-column cards | Wide case entries with clearer separation of source, status and decisions |
| Information | Own-repository snapshot called open-source evidence | Separate engineering evidence, recent prototypes and upstream timeline |
| Assets | Repeated base64 documents | Shared cacheable files; lazy below-fold images |
| Controls | Mixed hit targets, decorative animation | 44px main controls, keyboard focus, finite reveals and motion preferences |

Before capture exists in the conversation. Before/after export and candidate screenshots are incomplete; there is no claim of a validated visual comparison.

## 4. Creative direction

Five directions were evaluated by the design specialist:

| Direction | Assessment |
|---|---|
| Premium editorial engineering | Selected: fast reading, clear hierarchy, light visual identity, low interaction cost |
| Interactive engineering lab | Useful for demos, but more interaction friction |
| Minimal technical architecture | Credible but risks dense documentation presentation |
| Cinematic storytelling | Higher motion/rendering cost for limited recruiter benefit |
| Immersive engineering atlas | Exploration competes with quick evidence access |

Brand: system sans for reading, Georgia serif for identity/headlines, system monospace for evidence labels; warm ivory #f6f3eb, ink #20241f, muted #5d6258, vermilion #a73320. Original stylesheet, no copied commercial template.

## 5. Architecture and technology

Retained static HTML, CSS and JavaScript. Python standard library supplies repeatable build and loopback verification; Node built-in test runner checks the shared guide function. No framework migration, database, analytics, new application dependency or additional language for appearance. Astro/Next/React/Tailwind/shadcn, GSAP/Motion, Three/WebGL/Canvas were unnecessary for this scope.

The build copies an explicit public allowlist. CSP permits same-origin scripts/styles and the exact structured-data hash; no unsafe-inline, remote fonts, network API, analytics or third-party scripts. All public content remains in HTML; controls progressively enhance it. Original résumé and certificate bytes are preserved, not newly issuer-verified.

## 6. Motion inventory

- Native smooth anchor scrolling, disabled under reduced motion/manual off.
- Short one-time section arrival, with readable content before enhancement.
- Fine-pointer project-art scale on hover.
- Button press feedback, disabled by reduced motion/manual off.
- Filter selection and announced result count.
- Explicit local email-draft feedback; no simulated submission success.

No magnetic cursor requirement, indefinite decoration, rotating sphere, particle field, scroll interception or decorative 3D. CSS and browser preferences take priority. Rendered/touch behavior still needs the browser gate.

## 7. Project evidence

| Project | Current reviewed evidence | Portfolio representation |
|---|---|---|
| AUTO Orchestrator | Main c2ac6196; successful exact-head Python 3.11–3.14 CI | Early deterministic Python foundation; external adapters under development |
| CampusResolve AI | Main 99f89d57; CI successful; separate Pages deployment failed | Synthetic incident prototype, optional server-side Gemini and labelled fallback |
| RepRise | Main 22d660fb; Kotlin/Compose/Room/DataStore; no Actions/release returned | Offline-first Android project; APK/runtime unverified |
| CampusPilot AI | Main 93648217; Next/React/TypeScript; deterministic planning | Additional prototype; current-head runtime/screenshot unverified |
| CampusFlow | Main 2a41c2e7; TypeScript/Web Worker bounded solver | Additional synthetic prototype; historical 40 tests distinguished from fresh execution |

Sources:
- https://github.com/codewithutkarsh12/auto-orchestrator/actions/runs/47112596812
- https://github.com/codewithutkarsh12/campusresolve-ai/actions/runs/43856008903
- https://github.com/codewithutkarsh12/campusresolve-ai/actions/runs/43856008984
- https://github.com/codewithutkarsh12/DAILY-ONE-PUSHUP-INCREASE-
- https://github.com/codewithutkarsh12/CAMPUSPILOT-AI
- https://github.com/codewithutkarsh12/CampusFlow/blob/main/docs/VERIFICATION.md

No new application screenshots found. Existing profile cards remain explicitly labelled as profile cards. No fresh project runtime was executed. CampusPilot's repository-listed demo could not be freshly fetched by the evidence reviewer, so it was not promoted as a verified live demo. Existing CampusResolve demo link remains labelled documented, not verified.

## 8. Upstream contributions

| Date | Item | Verified status |
|---|---|---|
| 30 November | Pyrite #1970 | Open, unmerged, needs-rebase; submitted revision needed |
| 6 December | Musical-Match-Saga #361 | Open, assigned; AI assistance permitted; no user PR found |
| 9 December | ticket-to-pull-request #3 | Maintainer approved approach; API assignees empty; no user PR found |

Evidence:
- https://github.com/pyrite-wiki/pyrite/pull/1970
- https://github.com/hannahro15/Musical-Match-Saga/issues/361#issuecomment-7459197039
- https://github.com/simpleHacker0893/ticket-to-pull-request/issues/3#issuecomment-7561689768

No merged independent upstream contribution was identified in the returned author search. This is a scoped search result, not a complete historical census.

## 9–11. SEO, performance and accessibility

| Measure | Actual result |
|---|---|
| Lighthouse SEO / Performance / Accessibility / Best Practices | Not measured |
| LCP / CLS / INP | Not measured; targets remain unverified |
| HTML bytes | 335,496 → 43,214, 87.1% reduction |
| Total static build | 233,785 bytes at final code verification, including social image; not transfer timing |
| Guide tests | 22/22 pass |
| Static contracts | 11/11 pass |
| Real loopback HTTP tests | 5/5 pass |
| Candidate browser tests | 0 executed; setup blocked |
| Candidate six-width overflow / touch / keyboard | Pending |
| Internal anchors/local files | Static checks pass; does not prove external-link availability |
| Key authored color pairs | Calculated ratios 5.23:1–14.20:1; not a rendered accessibility audit |

No SEO ranking, Lighthouse score, browser console cleanliness, 30-second recruiter usability or performance target is claimed as achieved. Social metadata and crawl files are implemented. No Search Console or search-visibility account evidence was available/used.

## 12. Security and isolation

Work occurred in a separate local clone, local branch, with preserved HEAD and a loopback-only test server serving dist. This separates work from production; it is not a claim of a hardened VM or arbitrary-code security boundary. Source was inspected before tests. No private repository data was sent to an external analysis service. No credentials were validated externally.

Narrow reviewed-text scan found zero private-key, GitHub-token, AWS-access-ID, eval/Function or innerHTML-assignment matches in the selected HTML/config/JS/CSS files. See security-scan.json for exact scope. This is not exhaustive secret scanning or vulnerability assurance. No npm application dependencies exist; TruffleHog was not installed or run.

The user authorized task-local matching Chromium download after the missing-browser gate. Existing Playwright 1.62.0 attempted official Chrome Headless Shell 151.0.7922.34, revision 1234. Official CDN returned HTTP 403; installation exited 1 and no executable was installed. No network/sandbox bypass or alternative binary was attempted. Browser-dependent execution stopped.

## 13–14. Changed files and verification

Changed: index.html, vercel.json, README.md, test_browser.py, test_release.py.
Added: assets/site.css, assets/site.js, assets/guide.js, assets/contact.js, extracted image/PDF files, assets/social-preview.png, build.py, serve.py, robots.txt, sitemap.xml, .gitignore, .github/workflows/verify.yml, tests/guide.test.cjs, tests/test_static.py and evidence documents.

Verification commands and full output: verification.txt. All final executed commands there exit 0. Browser suite separately exited 5 with setup error because matching executable was absent; no browser test passed. Download exited 1. git diff --check passed. CI is configured only, not remotely verified. Production baseline is verified; V4 production is deliberately not deployed.

## 15. Reusable resources and provenance

Retrieved AUTO_Indexed_Library.zip and auto-button-lab.html. Archive SHA-256: 4a04ddffb8b01b4be504d11b2f63411a5aba37e0b730ed0157bba4cfd6271985. CRC read and relative-path check passed. All 24 bundled template-manifest entries matched. These prove internal integrity, not authorship or blanket license rights.

Reviewed portfolio-template source, registry and button patterns as references. Read attached readiness/security/evidence reports as dated evidence, not executable capabilities. Original-template redistribution scope remains unresolved, so no template or upstream implementation was copied into V4. Native press feedback, reduced-motion and focus principles were reimplemented. Jiro public catalog was inspected; Land-book web retrieval failed. No commercial asset, external dependency or copied upstream component was adopted.

## 16. Actual capability ledger

| Capability | Actual use/status |
|---|---|
| AUTO Universal auto-router | Loaded routing and approval-gates guidance; workflow only |
| auto-project-workflow | Loaded local engineering guidance |
| Karpathy coding workflow | Loaded minimal implementation/regression guidance |
| Browser control skill | Read routing/connection guidance; local extension JS tool unavailable |
| Library workflow | Loaded file retrieval guidance; retrieved two references |
| GitHub connector | Successful read-only repo/tree/ref/project/issue/PR/comment/CI research |
| Web search connector | Production/reference public retrieval; mixed access |
| Cloud browser / CUA | Production DOM and viewport screenshot inspection only |
| Shell, Git, Python, Node | Clone, local edits, extraction, build, source/static/HTTP/Node tests |
| Playwright | Existing package discovered; browser launch failed closed; approved download failed |
| Agent evidence | Independent current projects/OSS/CI research |
| Agent audit | Read-only defects, then independent static QA and 11-test suite |
| Agent design | Five-direction evaluation and consolidated CSS implementation |
| Primary agent | Implementation, guide RED/GREEN, HTTP verification, integration and report |

These are actual hosted tools/agents in this session, not a deployed multi-agent AUTO runtime. Initial guessed AUTO skill locator failed; discovery resolved the correct auto-router package. No missing capability was counted as verified.

## 17. Unused or unavailable

- Vercel connector discovered but not called: its fetch operation may create a temporary share link; public HTTP sufficed without external writes.
- Figma, Supabase, PostHog, Blender, shadcn/Lottie MCP, analytics/database/backend: not required, not activated.
- Hackathon Engine: competition/pitch workflow not relevant to this implementation.
- AUTO T3: no T3 session/bridge task; no claimed execution.
- Superpowers, additional Agent Skills, REA, Reverse API Engineer, Claude Red, ECC, product-design and security plugins: no redundant activation; source/headers reviewed directly under the relevant loaded workflow.
- Context7, Exa, Firecrawl, OpenSEO, Ubersuggest, Impeccable tools: not called; no external component adoption or paid/cost-uncertain diagnostics needed.
- Plugin Creator: no activation or modification.
- TruffleHog/whisper/PostHog/Blender candidates: not installed or runtime-verified here.
- Local browser, Chrome DevTools MCP, Playwright MCP: no verified executable MCP connection. Existing Python Playwright package is distinct from an MCP server.
- UI-motion candidate archive and wider historic hero/template collection: not fully retrieved or verified; the accessible indexed package was sufficient for reference selection.

## 18–19. Remaining blockers and release decision

1. Obtain a working approved sandbox-enabled browser where the official binary is reachable, or use an already approved environment. No approval alone fixes current HTTP 403.
2. Execute test_browser.py at 320, 390, 768, 1024, 1440 and 1920; capture after screenshots and validate all controls, no-JS, reduced motion, actual CSP, console, download, touch and focus.
3. Run rendered accessibility/contrast and Lighthouse measurements; assess real interaction performance. Physical-device touch testing remains separate from emulation.
4. Check externally linked demos and application screenshots where obtainable; validate current-host build compatibility in a separately authorized preview environment.
5. Review exact final source/diff and retain separate approval for commit/push/PR/deployment. Recheck time-sensitive OSS statuses before publication.

GO for source review. NO-GO for release. Pending gates are not simulated passes.
