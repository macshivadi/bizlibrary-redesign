# BizLibrary Redesign — 22-Page Clickable Preview Site

Responsive, clickable 22-page preview of the **BizLibrary** Jobs/Ive redesign built around a single shared design-token layer (`assets/tokens.css`), shared component stylesheet (`assets/site.css`), shared interactive engine (`assets/site.js`), and modular Python generator (`src-gen/build.py`) mirroring the target WordPress shared-block architecture.

## Highlights
- **Verified Brand Palette:** Clean Canvas (`#FFFFFF` / `#F3F7F5`), Mint Editorial (`#EAF6EE` / `#CCEED9`), Deep Teal Keynote (`#1C4A53` / `#16323E`), Primary CTA Green (`#008932`), Accent Green (`#00AB3F`). Zero off-brand purples/corals and zero auto-popups.
- **Interactive BizReady 60-Second Roleplay Demo** (`products/bizready.html`): Switch scenarios, click suggested replies or type custom replies, and watch live coaching rubric scores update.
- **Live-Spec Developers Portal** (`developers/index.html`): Interactive endpoint & language switcher (`cURL`, `C#`, `Node.js`) with Copy button for **Content API v1.1** (`https://content-api.bizlibrary.com/latest`) and **SCIM API v1.2** (`https://scim-api.bizlibrary.com/prod`), plus the **Expanding API Ecosystem** roadmap (**BizReady API** & **Analytics & Reporting APIs**).
- **Mobile Ergonomics:** Single responsive codebase with full-height mobile drawer and thumb-zone sticky bottom CTA bar.
- **Relative URLs Everywhere:** Works directly on local HTTP servers and GitHub Pages subpaths (`https://macshivadi.github.io/<repo>/`).

## Rebuild Pages
```bash
python3 src-gen/build.py
```
