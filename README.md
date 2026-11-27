# Target Malaria: Mosquito Mission

A landscape, mobile-first time-management game about running a mosquito research insectary in Uganda. Orders keep arriving while you are busy: move batches through the life cycle (eggs, larvae, pupae, adults), keep the equipment running, pass QC, and build a skilled team.

All organisations, programmes, strains, numbers and procedures in the game are fictional and simplified.

## Current version: v0.2.1

- Production line: Incoming, Hatchery, Larval room, Adult room, QC Lab, Dispatch
- Batches show their real life stage, with an illustrated scene and an info card for each room
- 17-step walkthrough tutorial
- Orders for named mosquito strains, each with its own colour and badge
- Staff with 1 to 5 skill stars, training, hiring and perks
- Equipment wear, faults, repairs and engineers
- Events, rush periods, streaks, 3-minute shifts, a bottleneck report and an upgrade shop

## Layout

| Path | What it is |
| --- | --- |
| `index.html` | The built game (one self-contained file). This is what Cloudflare Pages serves. |
| `src/game.html` | The game source, with a `/*FONTS*/` placeholder |
| `src/assets/` | Base64 favicon, home-screen icon and Target Malaria wordmark used by the build |
| `icons/` | App icons (32, 180, 192, 512 px) cut from the TM mosquito panel |
| `src/fonts.css` | Barlow and Barlow Condensed, embedded as base64 so the game works offline |
| `src/build.py` | Rebuilds `index.html` from the source |
| `tests/` | Playwright scripts: an automated multi-shift bot and a full tutorial run |
| `_headers` | Cloudflare Pages cache headers |

## Build and test

```
python3 src/build.py
pip install playwright && python3 -m playwright install chromium
python3 tests/play.py 6
python3 tests/tut.py
```

## Deploy

Cloudflare Pages is connected to the `main` branch. Framework preset None, no build command, output directory `/`. Every push to `main` redeploys.
