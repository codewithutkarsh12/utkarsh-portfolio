# V6.5 Light Edition — 2026-12-11

Source: V6.4 candidate. Fixed light appearance, removed dark/system preferences and controls, circular project and skill icons, latest-update medallion and brand/favicon. Retained six projects, source links, motion pause and accessibility fallbacks. No dependencies added. Replaced obsolete theme tests with light-only assertions.

Current evidence: 37 JavaScript tests, 38 static tests, 5 HTTP/security tests passed (80 total). Static build succeeded. Browser launch as root blocked by sandbox; unprivileged Chromium started but four targeted browser scenarios errored on administrator-blocked loopback navigation. No fresh Lighthouse or visual verification. Production gate pending. Latest LinkedIn project remains link-only pending details.

GitHub repository verified: codewithutkarsh12/utkarsh-portfolio (main remains V4). Vercel existing Hobby project utkarsh-portfolio linked to same repository. No remote writes; direct local file transfer to connector unavailable and container cannot resolve github.com. Do not deploy older main as V6.5.
