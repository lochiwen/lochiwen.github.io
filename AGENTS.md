# Portfolio project rules

- Read the current files before editing. Preserve manual edits and uncommitted work.
- Keep the current visual design, original six case studies, existing URLs, media, and resume links compatible.
- Make only changes needed for the current request. Do not redesign unrelated sections or copy content from an older portfolio.
- Use professional, concise English for public content and Traditional Chinese for user communication.
- Keep product claims evidence-based. Label early product maturity and separate personal product leadership from AI-assisted engineering.
- Never publish new case studies, push code, or replace the resume without the corresponding user authorization.
- Follow `PROJECT_OPERATIONS.md` for preview, resume handling, recovery, and publication. Keep private review material in ignored `.portfolio-review/`.
- Keep all published URLs stable, including the maintained routes below and existing resume/document asset paths. They are used in resumes, LinkedIn, and previously shared links.
- Use `Case Study` for case studies and `Live Demo` only for interactive products; apply the destination-based naming rules in `PROJECT_OPERATIONS.md` across all pages.
- Do not rewrite existing case study narratives unless the owner explicitly requests it. Prioritize remaining work on Libera, Ambient Display, and AI Spiritual Advisor; avoid unrelated changes or repeating checks that already passed.


## Official repository and deployment

- The only official portfolio repository is `lochiwen/lochiwen.github.io`; the public site is `https://lochiwen.github.io/`. Local folder names or locations never determine the deployment target.
- Before each release, confirm the remote repository, current remote head, and actual GitHub Pages source. The verified source is `master` at the repository root; recheck it rather than assuming the default branch is the publishing branch.
- Preserve the approved design, project order, content, links, and assets. Review an explicit file list before committing or uploading; exclude private review records, backups, credentials, and unrelated work.
- Publishing always requires authorization for that release. Authorization for one release does not authorize future releases. Do not treat local preview success or a successful upload as proof the public site has updated.
- After publishing, wait for the Pages build/deploy result, then open the public site in an independent signed-out browser. Verify the delivered files, desktop/mobile behavior, internal links, images, media, demos, contact actions, resume downloads, and relevant external destinations. Distinguish verified success, failure, and access/automation limitations.
- Use `check_site.py` for repeatable local reference checks and optional HTTP checks. HTTP success alone does not prove that the intended content is visible; inspect third-party destinations separately.

## Stable public routes

Maintain these paths beneath `https://lochiwen.github.io/`:

- `/`
- `/glossary.html`
- `/libera.html`
- `/ai-spiritual-advisor.html`
- `/interactive-annotation-hub.html`
- `/ambient-display.html`
- `/smart-audio-transcript-player.html`
- `/toefl-ai-writing-tutor.html`
- `/lingua-quest.html`
- `/mental-health-workshop.html`

Previously distributed resume links must always lead to the latest corresponding published project content. Changes to project names, content, layout, images, or repository structure must not break these routes. Any necessary URL change requires explicit approval and preservation of the old URL with a suitable redirect to the corresponding current page, not an unrelated homepage.

## Resume and legacy compatibility

- Preserve supplied resume PDFs byte-for-byte, including all embedded links. Replace only the authoritative `assets/chi-wen-michelle-lo-resume-2026.pdf`; the approved PDF-only workflows maintain the other three aliases. Verify all four public hashes against the supplied original, and inspect actual PDF link annotations. Do not regenerate or edit the PDF.
- All portfolio links to the owner's LinkedIn profile use `https://www.linkedin.com/in/chi-wen-lo/`.
- Preserve the old repository `lochiwen/chi-wen-michelle-lo-portfolio`. It is now a compatibility-only repository: retain per-page redirects, existing assets, and automatic resume mirrors; never maintain a second copy of portfolio content there. Never delete it or silently overwrite its local uncommitted work.
- Legacy compatibility work must not delay an authorized release of the current portfolio. Do not change third-party sharing permissions or account settings without explicit authorization.

## Legacy compatibility and historical links

- The old repository is compatibility-only. Keep its Pages hosting, per-page redirects and published assets. Never copy the canonical portfolio into a second site.
- Existing redirect stubs automatically show the latest matching canonical page and preserve query/fragment in JavaScript-enabled browsers. Keep each case mapped to its own page. If a public path changes, implement compatibility in the same release.
- Audit affected historical website and PDF links before publishing. Check both roots, all maintained case-study routes, public assets and all four resume URLs after each relevant release in a signed-out browser; upload/build success alone is insufficient.
- Use one owner-approved PDF as the source: `assets/chi-wen-michelle-lo-resume-2026.pdf` in this repository. PDF-only automatic updates and publication-triggered notifications were explicitly authorized. `.github/workflows/resume-aliases.yml` normalizes the canonical alias after Pages publication; `scripts/notify_legacy.py` notifies the legacy workflow only when its public PDF copies need updating (or during an explicit manual recovery/test). The legacy workflow has no schedule or Pages-completion trigger and modifies only its two resume aliases. Never resume periodic checks or monthly keepalive commits without authorization.
- Keep `scripts/resume_sync.py` restricted to PDF aliases. Do not synchronize website content, regenerate redirects, or enable the archived broad `scripts/compatibility.py` CLI. The old compatibility manifest remains a historical snapshot, not current sync status.
- A resume release is complete only after both workflows succeed and all four public downloads match the approved PDF byte-for-byte. Inspect notification, legacy-run and public-verification failures and retry as documented. The owner-configured canonical Actions secret is `SYNC_NEW_RESUME_TO_OLD_PORTFOLIO_TOKEN`, scoped to Actions write in the legacy repository. Never read or print its value. If missing, revoked or expired, report the failed update; do not claim legacy files were synchronized. Changing a Secret name requires updating the workflow and script references together.
- Preserve historical URLs and their purposes; do not turn unrelated demos, videos or documents into homepage redirects. Do not change third-party account data, sharing settings or credentials without specific authorization.
- Keep the historical URL inventory, PDF annotation evidence, failures, inaccessible records and release report private in `.portfolio-review/`. Never infer that all previously sent resumes or external profile fields have been inspected when those records are unavailable.
