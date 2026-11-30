# PoultryGuard AI: project page

A small, static, mobile-first website for the poster **"PoultryGuard AI: AI-assisted post-mortem inspection of broiler carcasses for food safety"**, presented at the Digital Animal Health and Production Challenge 2026 (ICT4Health Closing Workshop, 9 December 2026, Hanoi). Visitors reach it by scanning the QR code on the poster.

PoultryGuard AI is a **concept-stage** proposal. No data has been collected and no model has been trained yet; the page describes the planned system only.

## Folder structure

```
index.html                     the page (single file, no build step)
styles.css                     all styles (system fonts, no external assets)
.nojekyll                      tells GitHub Pages to serve files as-is
assets/
  PoultryGuard_workflow.png    conceptual workflow illustration
  qr/                          optional output of make_qr.py
scripts/
  deploy.py                    one-command deploy (tools check, login, push, GitHub Pages)
  make_qr.py                   optional QR generator (not used by deploy)
  requirements.txt             libraries for make_qr.py only
QUICKSTART.md                  one-command deployment guide (Vietnamese)
```

## Preview locally

```
python3 -m http.server 8000
```

Then open http://localhost:8000 in a browser. Press `Ctrl+C` in the terminal to stop.

## Deploy

See [QUICKSTART.md](QUICKSTART.md) for deployment to GitHub Pages and QR code generation.

## Editing content

All text lives in `index.html`. References must be real, verified papers (see the HTML comment in the References section).
