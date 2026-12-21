/* Shared by the browser and Node regression suite; no network or stored state. */
(function (root) {
  'use strict';
  const projects = [
    [/\b(reprise|push[ -]?ups?|android|kotlin)\b/i, 'RepRise is an offline-first Android habit tracker using Kotlin, Jetpack Compose, MVVM, Room and DataStore. Project stack is not a personal proficiency claim. Repository: https://github.com/codewithutkarsh12/DAILY-ONE-PUSHUP-INCREASE-'],
    [/\b(campusresolve|gemini|incident)\b/i, 'CampusResolve AI is a synthetic-data incident-triage prototype with optional server-side Gemini and a deterministic fallback. It is not production-ready. Repository: https://github.com/codewithutkarsh12/campusresolve-ai'],
    [/\b(auto|orchestrator|orchestration)\b/i, 'AUTO Orchestrator is an early-stage Python foundation for task decomposition, skill routing and dependency-aware execution. External actions need reviewed adapters and approval. Repository: https://github.com/codewithutkarsh12/auto-orchestrator']
  ];
  const skills = 'Programming and web foundations are ongoing learning. Project case studies list implementation technologies, not personal proficiency. My toolkit includes GitHub, planning, prompt writing, AI-assisted prototyping and output review.';
  function respond(input) {
    const q = String(input ?? '').trim().slice(0, 240);
    const badge = 'Claude Academy issued the Claude 101 badge on December 19, 2026. Course topics include prompt refinement, Claude Projects and Artifacts. See Credentials for the original image and verification link.';
    if (/\b(claude|badges?)\b/i.test(q)) return badge;
    if (/\b(certificates?|credentials?|certifications?)\b/i.test(q) && !/\b(ey|microsoft|passport)\b/i.test(q))
      return badge + ' The AI Skills Passport certificate from EY and Microsoft is also displayed there. Its issuer verification is pending.';
    if (/\b(ai skills passport|certificate|credentials?|microsoft|ey)\b/i.test(q)) return 'The AI Skills Passport completion certificate from EY and Microsoft is displayed in Credentials. Independent issuer verification is pending.';
    if (/\b(auto|orchestrator|campusresolve|reprise)\b/i.test(q)) {
      const namedProject = projects.find(([pattern]) => pattern.test(q));
      if (namedProject) return namedProject[1];
    }
    if (/\b(programming|coding|code in|programming languages?|python|javascript|typescript)\b/i.test(q)) return skills;
    if (/\b(spoken|speak|communication|marathi|hindi|english|german)\b/i.test(q)) return 'Communication languages listed: Marathi, Hindi, English and German. English practice is ongoing; German proficiency is not stated.';
    const project = projects.find(([pattern]) => pattern.test(q));
    if (project) return project[1];
    if (/\b(github|repositories|repository|source code)\b/i.test(q)) return 'Public GitHub profile and repositories: https://github.com/codewithutkarsh12 — see Engineering Evidence for dated checks and Open Source for contribution status.';
    if (/\b(languages?)\b/i.test(q)) return 'Do you mean programming languages or spoken languages? Please specify either topic.';
    if (/\b(internship|internships|hire|contact|email|resume|résumé|collaboration)\b/i.test(q)) return 'Utkarsh is open to software engineering and applied AI internship conversations. Contact bhosaleutkarsh3333@gmail.com or download the résumé in Contact.';
    if (/\b(education|degree|college|bca|pune)\b/i.test(q)) return 'Utkarsh is pursuing BCA at NMIET (PCET), Pune, from 2026; expected graduation is 2029.';
    if (/\b(skills?|toolkit|technology|technologies)\b/i.test(q)) return skills;
    return 'I can answer only questions about documented portfolio projects, skills, education, credentials and contact. Try a suggested topic.';
  }
  if (typeof module !== 'undefined' && module.exports) module.exports = respond;
  else root.portfolioAnswer = respond;
})(typeof window !== 'undefined' ? window : globalThis);
