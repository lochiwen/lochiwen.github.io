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

Both filenames also remain publicly reachable beneath `https://lochiwen.github.io/chi-wen-michelle-lo-portfolio/assets/`. They are now maintained by the approved compatibility workflow in the old repository. Keep the old local project’s uncommitted work isolated; use the remote main branch or an isolated checkout for maintenance.

When the owner supplies the new PDF, preserve the original bytes, formatting, and embedded hyperlinks. Back up both current PDFs privately, replace both public paths with identical supplied bytes to keep old URLs compatible, and verify the download hashes, opening behavior, and internal links. Do not regenerate a PDF or infer that the filename's year proves it is the latest version.

## Recovery and deployment

Before editing, record the Git branch/status and preserve uncommitted and untracked work. Private recovery snapshots must include source, assets, and Git state, while excluding regenerable caches.

Restore into a separate comparison directory first; merge only the necessary files so later work is not lost. Reinstall Python and Git on another computer, reauthorize GitHub, and update the Codex project location. Browser state, chat history, permissions, and deployment settings do not necessarily move with the folder.

GitHub Pages publication and remote pushes require explicit approval. The current repository branch is `master`; do not change the old repository or deployment configuration as part of content edits.


## Repeatable release checks

Run `python3 check_site.py` from any working directory by passing the script’s path. It resolves the project root from its own location and validates local files and fragments. To check the published site as well, use `python3 check_site.py --base-url https://lochiwen.github.io/ --online --output .portfolio-review/link-check.json`. External HTTP failures require browser review; authenticated, rate-limited, and automation-blocked pages must not be marked as verified public access.

The maintained public route list and authorization requirements live in `AGENTS.md`. After every approved release, confirm the GitHub Pages workflow completed for the release commit and compare public content with the reviewed local files. Keep complete release manifests, per-link browser results, PDF annotation inventories, and resume hashes privately in `.portfolio-review/`.

## One content source, permanent legacy links

The old repository is a compatibility layer, not a second portfolio. All homepage/case-study HTML is a small redirect stub to the corresponding canonical route. JavaScript preserves query and fragment; a noscript refresh and clickable fallback retain access when JavaScript is disabled (a static no-JavaScript refresh cannot preserve arbitrary query/fragment values). Do not remove old assets or disable Pages.

### Updating the resume once

1. With the owner's approval, replace only `assets/chi-wen-michelle-lo-resume-2026.pdf` with the supplied original bytes; do not edit or regenerate it.
2. Publish the authorized master commit as usual. The normal root Pages build finishes, then `Maintain canonical resume aliases` copies the same bytes to the other alias and deploys the website artifact. Generated `portfolio-compatibility.json` records routes, size and SHA-256.
3. `Sync legacy compatibility` in the old repository checks at minutes 17 and 47 each hour, or after a legacy Pages build/manual run. It reads the canonical public manifest and PDFs, rejects inconsistent/non-PDF responses, and mirrors only resume aliases and redirect stubs. Existing images and documents remain intact. Usually the next scheduled check completes the mirror; GitHub schedules are not an immediate-delivery guarantee.
4. Verify all four public URLs against the supplied file hash. Do not announce a completed resume release while old URLs still return the previous PDF. The two custom workflows fail visibly when public verification fails. GitHub notification delivery follows the owner's account settings; no private credentials or custom email service is used.

The legacy workflow makes one small verified state commit per calendar month so its public-repository schedule is not disabled after 60 inactive days. It uses the shared script from the canonical repository and its own temporary GITHUB_TOKEN. Both workflows commit only derived files, use non-force pushes, preserve concurrent edits, and explicitly deploy artifacts because bot-token commits do not trigger the ordinary Pages build. Branch publishing remains master/root (canonical) and main/root (legacy); custom deployments originate from those same branches.

Test maintenance changes with `python3 scripts/test_compatibility.py`. `compatibility.py prepare` requires an explicit new output directory and builds a public-only artifact, excluding Git/private review/tools. Use an isolated checkout for manual tests. A failed fetch/hash check stops before replacing files; a failed non-force push must be resolved after inspecting concurrent changes. A failed public check remains a failed release even if Pages uploaded successfully.

Keep the GitHub Actions workflows enabled. If a permission or environment policy blocks deployment, report it and restore the approved mechanism rather than silently maintaining two websites. Re-run the relevant workflow after a corrected failure, then check public URLs in a signed-out browser.
