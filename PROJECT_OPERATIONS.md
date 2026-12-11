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

### PDF updates triggered by publication

Update only `assets/chi-wen-michelle-lo-resume-2026.pdf` in the canonical master branch during an owner-authorized release. Preserve the supplied PDF exactly. The second canonical alias is `assets/chi-wen-michelle-lo-resume.pdf`; both names also exist beneath the old `/chi-wen-michelle-lo-portfolio/` prefix. All four must deliver identical bytes. Merely providing a URL or changing a button does not replace the authoritative PDF; first obtain and publish the owner-approved PDF at this fixed path.

The canonical `resume-aliases.yml` runs after its normal Pages publication succeeds, or manually. It validates the primary PDF, copies its exact bytes to the canonical alias when needed, explicitly deploys the site's existing public files, and verifies the two public downloads. It then calls `scripts/notify_legacy.py`. This script checks whether the legacy public PDFs already match; if so, it skips notification. Otherwise it requests the legacy `compatibility.yml` workflow through GitHub's workflow_dispatch API, passing the approved SHA-256. It waits for that exact returned run ID to finish successfully and independently verifies all four public downloads. Upload or workflow success alone is insufficient.

The legacy workflow runs only on this notification or an explicit manual Run workflow. There are no cron or Pages-completion triggers and no periodic PDF polling. It reads the already-published canonical PDF, rejects mismatched aliases or a stale expected hash before changing files, and updates only its two PDF aliases. Its deployment contains its own unchanged redirects/resources, not a copy of the canonical website. No-change checks skip deployment. The old `.resume-sync-state.json` is retained as a historical record but never updated; monthly keepalive commits have been removed. The broad `scripts/compatibility.py` CLI and old compatibility manifest remain inactive/historical.

#### Credential and minimum permissions

The canonical repository Actions secret is named `SYNC_NEW_RESUME_TO_OLD_PORTFOLIO_TOKEN`, selected and configured by the owner. A fine-grained token requires only Actions read/write for `lochiwen/chi-wen-michelle-lo-portfolio` (plus GitHub's mandatory metadata read); it does not need Contents write, administration, or access to other private repositories. Actions permission cannot be restricted to one workflow, so protect it as an Actions repository secret. Each repository uses its own short-lived GITHUB_TOKEN to commit its allowed PDF changes and deploy Pages. Never expose the dispatch token in files, logs, reports, arguments or chat. Do not change account permissions without authorization.

Secret names and script/workflow references must match exactly. The actual token expiry is chosen by the owner and cannot be inferred from its name; the setup link suggested 365 days. Replace the Secret value before expiry if one was set, retaining its name. A missing/expired/revoked token fails the canonical notification step; no synchronization is claimed. Actions shows the failure and summary. Notification email delivery depends on the owner's existing account settings and is not guaranteed. No paid service is introduced.

#### Verification, retry and recovery

Before a resume release, validate the supplied PDF locally and inspect its embedded links. Source validation inside automation protects the compatibility copies, but the normal site release publishes the primary first. After publication check **Maintain canonical resume PDFs** and, when dispatched, **Sync legacy resume PDFs**. Compare all four downloaded PDFs with the approved original. Notification happens during the release rather than waiting for a fixed interval; GitHub queue/deployment time can still vary.

For an explicit end-to-end test or repair, use Run workflow on the canonical workflow with `force_legacy_sync=true`; this dispatches the existing approved PDF without inventing new public content. The default is false. If the notification fails, inspect its run/summary and the linked legacy run, repair the credential or source/network problem, then rerun. Pages uploads use a unique run/attempt name, and deployment waits until that named artifact is readable. This avoids transient upload-index delays and duplicate artifact ambiguity when a failed run is retried. The built-in token has Actions read only for this readiness check; the cross-repository token permissions are unchanged. Retry the failed run after a transient service error. Concurrent updates are protected by non-force Git pushes, a predeployment branch check and the requested PDF hash; re-run against the latest approved source if another release supersedes it.

Run `python3 -m unittest discover -s scripts -p 'test_*.py' -v` for isolated changed-PDF, no-change, stale-hash, missing-secret, failed-run and public-hash tests. Do not publish fake resume content for tests. Fetch generated alias commits before later edits; never force-push over them. Recovery restores only maintenance files from a known-good commit and preserves later work. Do not silently re-enable periodic synchronization. Keep complete release evidence private in `.portfolio-review/`.

### Historical URL checks

Before a change, review the affected current and legacy routes and the actual URI annotations in relevant resumes. After publication, verify the public page destination, expected content, query/fragment behavior, desktop/mobile display, PDF hashes and retained resources. Preserve original URL purpose. Fix owned URLs where possible; report third-party login walls, inaccessible private profile fields and unavailable sent attachments without modifying account settings.

The old repository and published assets must not be deleted or disabled. Future URL changes must ship their compatibility handling at the same time. Keep the audit inventory and release evidence private, and distinguish actual public verification from code checks or deployment success.
