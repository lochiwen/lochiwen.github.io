# Portfolio maintenance

This is a buildless HTML/CSS/JavaScript portfolio. GitHub Pages remains the production host. No package installation or external service is needed for local preview.

## Preview safely

From this folder, run `python3 preview.py`, then open the printed loopback URL. Python 3.10 or newer is required. Use `--port 8766` if the default port is occupied. Stop the server with Ctrl+C.

The preview is read-only: it does not save edits, restore commits, or publish. It exposes only public page files and assets; private review notes and Git metadata are excluded. Paths resolve from the script, so a renamed folder, spaces, or a different launch directory do not change the site root.

## Content and evidence

- Use `https://www.linkedin.com/in/chi-wen-lo/` for every link to the owner’s LinkedIn profile. Preserve existing button labels and styling; when displaying a URL as text, use `linkedin.com/in/chi-wen-lo`.
- Preserve all existing projects and URLs, including `index.html#work`.
- Keep all nine projects in the original Selected work section, `index.html#work`, using the original card format. Keep the owner-approved source and visual order: Glossary, Libera, AI Spiritual Advisor, Interactive Annotation Hub, Ambient Display, Smart Audio Transcript Player, TOEFL AI Writing Tutor, Lingua Quest, and Mental Health Workshop. Glossary stays featured; use the same reading order on desktop and mobile.
- `index.html#product-work` remains a compatible anchor on that same section heading, not a separate section.
- Product pages: `libera.html`, `ai-spiritual-advisor.html`, and `ambient-display.html`.
- Each new case study includes Product Context and the owner-approved Key Features (Key Features & System Design for AI Spiritual Advisor), using the existing facts-list and numbered-feature patterns. Preserve its development history, design decisions, user journey, and honest status disclosures. List only supported implemented features; label planned extensions separately.
- All case-study feature cards use bold block titles followed by separate description lines; every description line aligns with the first letter of its title, as in Glossary. Preserve original wording and order. Only the three new projects have status icons; do not add them to older projects.
- Product-specific presentation lives in `product-case-studies.css`; compact home-page card spacing is scoped to `#work` in `styles.css`. Preserve the original featured colors, two-column desktop span, and responsive grid.
- Use the owner-supplied home-card descriptions verbatim for Libera, Ambient Display, and AI Spiritual Advisor. The Libera card title is `Libera: Personalized Book Club Matching Platform`. Preserve the six older cards' original titles, descriptions, categories, and skill tags except for explicitly requested corrections and button naming. Keep detailed maturity and QA notes in the case studies, and preserve existing case study narratives. Preserve stable `data-pill-group-id` values when reordering cards so browser-stored tags stay with the correct project.
- Preserve all 18 approved feature titles, full English descriptions, and per-project order exactly. Do not add supplementary small-print paragraphs inside feature cards. Keep necessary implementation limits in the existing section-level scope or Current Status content, separate from the approved copy. Put feature titles first, with a half-filled circle for partial implementations and a dashed circle for planned capabilities fixed at the same top-right position in each card; use the same deep-orange color in the icons and shared legend. Explain symbols once per feature section. Omit Implemented labels and preserve the existing card colors. Give status icons accessible text alternatives. Planned AI scheduling and thematic alignment (Libera), and persistent worldview modeling (AI Spiritual Advisor), must remain clearly marked as future development. Ambient Display’s proficiency filtering and independent content/page rotation are partial implementations. Keep the owner’s Chinese editorial guidance and competency matrix private.
- Screenshots in `assets/case-studies/` show actual public product UI. Do not replace them with fabricated screens or expose conversation history.
- The products are early functional versions. Distinguish AI-assisted development from runtime AI, implemented functions from proposals, and automated checks from external research or expert validation.
- Private evidence mappings, QA reports, and recovery materials belong in the ignored `.portfolio-review/` directory. Review notes must not be published as website content.
- Draft case studies require the owner's content approval before publication. Do not stage all files or use a publishing shortcut.

## Stable case study URLs

The owner uses these exact URLs in a resume. Keep the existing lowercase, hyphen-separated HTML filenames and do not rename, remove, or change these paths without explicit owner approval:

| Product | Fixed production URL |
| --- | --- |
| Libera | https://lochiwen.github.io/libera.html |
| Ambient Display | https://lochiwen.github.io/ambient-display.html |
| AI Spiritual Advisor | https://lochiwen.github.io/ai-spiritual-advisor.html |

These are permanent public paths used in the owner’s resume; keep them mapped to the latest published version of the corresponding project. Keep a prominent official product demo link near the start of every case study. After the owner reviews the preview and explicitly approves publication, verify all three public pages, their demo links, and every current and legacy resume download against the supplied PDF. Resume replacement must preserve the supplied file exactly.

## Button naming

Apply the same labels across the home page and every case study:

- **Case Study**: links to a portfolio case study.
- **Live Demo**: links directly to a usable interactive product or prototype.
- **Product Overview**: product introductions or landing pages. Do not label static pages, videos, PDFs, or presentations as live demos.

Glossary's root URL is an overview; `/demo` is interactive. Libera's root URL is an overview; `/clubs` provides guest discovery. Keep both existing overview URLs and the direct demo entrances. Retain descriptive video, report, resume, and navigation labels appropriate to their purpose. Preserve hrefs, styling, and link behavior when updating labels.

Keep standalone Key Decisions buttons removed; preserve decision sections and their case-study navigation links. Use `Early release · UI/UX refinement ongoing` for the short early-release note. Keep detailed maturity limitations in the case content instead of adding routine access instructions to the hero.

The AI Spiritual Advisor conversation screenshot is an owner-supplied example, stored unchanged in `assets/case-studies/ai-spiritual-advisor-conversation.jpg`. It introduces the conversation flow; the source-library screenshot remains supporting evidence. Do not treat the pictured answer or automated verification badge as expert validation.

The Ambient Display case study uses three unchanged owner-supplied screenshots in a viewing → layout editing → page customization sequence. The third image shows Pages selected, with Rotation available as a separate tab. Preserve accurate captions and full-size image links.

## Resume replacement

The current page has two resume links, both pointing to `assets/chi-wen-michelle-lo-resume-2026.pdf`. An older publicly reachable alias, `assets/chi-wen-michelle-lo-resume.pdf`, also exists.

Both filenames also remain publicly reachable beneath `https://lochiwen.github.io/chi-wen-michelle-lo-portfolio/assets/`. They remain byte-identical compatibility copies of the approved resume. PDF-only automatic synchronization is enabled with the owner’s 2026-12-10 authorization. Update only the authoritative canonical PDF, then verify the workflows and all four public hashes. Preserve the old local project’s uncommitted work.

When the owner supplies the new PDF, preserve the original bytes, formatting, and embedded hyperlinks. Back up the current PDFs privately, replace only `assets/chi-wen-michelle-lo-resume-2026.pdf` with the supplied bytes, and publish the authorized change. The workflows update the other three aliases. Verify all public download hashes, opening behavior, and internal links. Do not regenerate a PDF or infer that the filename's year proves it is the latest version.

## Recovery and deployment

Before editing, record the Git branch/status and preserve uncommitted and untracked work. Private recovery snapshots must include source, assets, and Git state, while excluding regenerable caches.

Restore into a separate comparison directory first; merge only the necessary files so later work is not lost. Reinstall Python and Git on another computer, reauthorize GitHub, and update the Codex project location. Browser state, chat history, permissions, and deployment settings do not necessarily move with the folder.

GitHub Pages publication and remote pushes require explicit approval. The current repository branch is `master`; do not change the old repository or deployment configuration as part of content edits.


## Repeatable release checks

Run `python3 check_site.py` from any working directory by passing the script’s path. It resolves the project root from its own location and validates local files and fragments. To check the published site as well, use `python3 check_site.py --base-url https://lochiwen.github.io/ --online --output .portfolio-review/link-check.json`. External HTTP failures require browser review; authenticated, rate-limited, and automation-blocked pages must not be marked as verified public access.

The maintained public route list and authorization requirements live in `AGENTS.md`. After every approved release, confirm the GitHub Pages workflow completed for the release commit and compare public content with the reviewed local files. Keep complete release manifests, per-link browser results, PDF annotation inventories, and resume hashes privately in `.portfolio-review/`.

## One content source, permanent legacy links

The only content source is `lochiwen/lochiwen.github.io` (master/root). The old repository retains its main/root Pages site and redirect stubs. Old home and case-study URLs automatically open the corresponding latest canonical pages; changes to text, images, design or existing projects require no second-site update. Do not duplicate the website.

Redirects use `location.replace(target + location.search + location.hash)`, a canonical link, a noscript refresh and a clickable fallback. This is a static-browser redirect, not an HTTP 301. With JavaScript disabled, the static fallback opens the right page but cannot retain arbitrary query/fragment values. Preserve old document and image URLs as resources rather than redirecting them all to the homepage.

### PDF-only automatic updates

The owner updates one authoritative file, `assets/chi-wen-michelle-lo-resume-2026.pdf`, in the canonical master branch during an authorized resume release. Never edit or regenerate its PDF contents. Its stable alias is `assets/chi-wen-michelle-lo-resume.pdf`; both paths also exist under the old `/chi-wen-michelle-lo-portfolio/` prefix. All four must deliver identical bytes.

The canonical `resume-aliases.yml` runs after the normal `pages-build-deployment` workflow succeeds (or manually from Actions). It validates the primary PDF, copies its bytes to the canonical alias, commits only a changed alias, explicitly deploys the existing public files and verifies both public downloads. Keep the explicit upload/deploy steps so delivery does not depend on whether a bot commit starts a separate Pages build. A subsequent normal Pages build may run for the same committed files; the next legacy check makes no changes and skips deployment.

The legacy `compatibility.yml` checks at minutes 17 and 47 of every hour, after its normal Pages build, or on manual Run workflow. It reads the two canonical **public** PDFs and rereads the primary to reject inconsistent deployments. It updates only its two PDFs and `.resume-sync-state.json`, then deploys its own unchanged redirect stubs/resources and verifies all four downloads. It does not copy canonical HTML, images or case studies. The shared implementation lives only in canonical `scripts/resume_sync.py`; the old broad compatibility script stays blocked.

The monthly verified-state commit records only the month and PDF hash, preventing the public repository's scheduled workflow from becoming inactive after 60 days without activity. It is maintenance metadata, not a second content source. No-change checks skip deployment. GitHub may delay scheduled runs, so allow the next 30-minute check plus deployment time rather than promising an exact completion deadline.

Before editing again, fetch and incorporate generated alias commits rather than force-pushing over them. The primary source still requires an owner-authorized publication; merely changing a local file does not start remote automation.

Security and failure handling: standard-library code validates PDF size/header/end marker, refuses symlink destinations, checks byte hashes, stages only allowed PDF/state paths, and uses non-force pushes plus a stale-checkout guard. Source or download validation failure prevents an automated deployment and preserves the existing legacy copies. Because the primary source is published by the normal site release first, validate the supplied PDF locally before publishing it. A post-deployment mismatch fails the run and is reported in its step summary. Failures are visible in Actions; email delivery depends on the owner's existing notification settings. The temporary built-in GITHUB_TOKEN is restricted to its own repository; no PAT, cross-repository write credential or paid service is needed. Keep action versions pinned.

After replacement, check **Maintain canonical resume PDFs** in the canonical repository's Actions and **Sync legacy resume PDFs** in the legacy repository's Actions. Once both succeed, independently download the four URLs and compare SHA-256 with the approved original. If delayed, use Run workflow in the legacy Actions page; if failed, inspect the failing step, resolve the source/network/concurrent-edit issue and rerun. Never call a resume release complete solely because code was pushed. Automated checks validate bytes, not the correctness of links embedded in a newly supplied PDF; inspect those links separately at each resume release.

Run `python3 -m unittest discover -s scripts -p test_resume_sync.py -v` for isolated future-update/failure tests. Recovery: restore maintenance files from a known-good commit without resetting unrelated work, or temporarily remove automatic triggers and retain the currently deployed PDFs. Report any pause explicitly; do not claim paused aliases still update unattended. Keep the older `portfolio-compatibility.json` as a historical snapshot only.

### Historical URL checks

Before a change, review the affected current and legacy routes and the actual URI annotations in relevant resumes. After publication, verify the public page destination, expected content, query/fragment behavior, desktop/mobile display, PDF hashes and retained resources. Preserve original URL purpose. Fix owned URLs where possible; report third-party login walls, inaccessible private profile fields and unavailable sent attachments without modifying account settings.

The old repository and published assets must not be deleted or disabled. Future URL changes must ship their compatibility handling at the same time. Keep the audit inventory and release evidence private, and distinguish actual public verification from code checks or deployment success.
