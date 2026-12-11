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

- Preserve supplied resume PDFs byte-for-byte, including all embedded links. Update both current public resume aliases together, verify their hashes against the supplied original, and inspect all actual PDF link annotations. Do not regenerate or edit the PDF.
- All portfolio links to the owner's LinkedIn profile use `https://www.linkedin.com/in/chi-wen-lo/`.
- Preserve the old repository `lochiwen/chi-wen-michelle-lo-portfolio`. It is now a compatibility-only repository: retain per-page redirects, existing assets, and automatic resume mirrors; never maintain a second copy of portfolio content there. Never delete it or silently overwrite its local uncommitted work.
- Legacy compatibility work must not delay an authorized release of the current portfolio. Do not change third-party sharing permissions or account settings without explicit authorization.

## Active legacy compatibility

- The legacy homepage and each case study automatically redirect to the corresponding canonical page, preserving query strings and fragments. Preserve these stubs and Pages hosting. They require no update when canonical page content changes.
- The only resume source to replace is `assets/chi-wen-michelle-lo-resume-2026.pdf`. The canonical workflow derives the other alias byte-for-byte; the legacy workflow mirrors both published aliases after validating the public manifest, PDF signature, size, and SHA-256.
- `scripts/compatibility.py` is the shared maintenance implementation. Keep the canonical manifest and legacy mirror generated, not manually edited. Do not copy the actual site content to the legacy repository.
- After the normal master/root Pages build, `.github/workflows/resume-aliases.yml` normalizes aliases and explicitly deploys a verified artifact. The legacy workflow checks every 30 minutes (GitHub scheduling can be delayed) and on legacy Pages publication/manual runs. A monthly verified state commit prevents the 60-day public-repository schedule inactivity timeout.
- These workflows use only each repository's ephemeral GITHUB_TOKEN, with contents/write for derived aliases and pages/write plus id-token/write for deployment. Never add personal credentials. Read canonical public content without cross-repository write permission.
- Every release must verify both current and legacy routes. Every resume replacement must verify all four public PDF aliases match the approved original; wait for the asynchronous mirror before claiming completion. Workflow errors must fail visibly in Actions and its step summary; investigate failures instead of marking a partial publication complete.
- The monthly state commit and derived resume/redirect updates are maintenance authorized with this mechanism; future substantive site changes still require the owner's release authorization. Do not alter account-level notification or security settings without consent.
