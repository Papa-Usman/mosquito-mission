# Target Malaria: Mosquito Mission

A landscape, mobile-first time-management game about running a mosquito research insectary in Uganda. Orders keep arriving while you are busy: move batches through the life cycle (eggs, larvae, pupae, adults), keep the equipment running, pass QC, and build a skilled team.

All organisations, programmes, strains, numbers and procedures in the game are fictional and simplified.

## Current version: v0.3.2 (the long game)

- v0.3.2: auto-transfers and the egg auto-loader now wait 4s before moving a batch (2s with a second upgrade level) and can jam. A jam stops that conveyor until you tap Clear jam, or a free 4-star engineer clears it. Jams get more likely at higher facility levels.

- v0.3.1: Abbey, Master Engineer, joins your team when the facility reaches level 5. He fixes twice as fast as any other engineer, services and repairs by himself, and every room wears 10% slower while he is on the team. He does not take up an engineer place.

- 8 facility levels, from Field Insectary to Continental Hub. Each level has a checklist (reputation, orders delivered, team size, research projects, audit grade, cost) and unlocks new kit, rooms and staff places
- Site building: limited building modules, 4 plot expansions, room expansions up to size 5, and 5 buildings (Staff Room, QA Office, Research Lab, Central Stores, Engineering Workshop)
- Research tree of 20 projects paid for in research points (🧬), earned from study orders and the Research Lab
- New staff roles: QC scientists, research scientists and a facility manager, with team limits that grow with each level
- 18 equipment lines (about 45 upgrade levels) gated by facility level, plus Exceptional quality orders
- Rising difficulty: bigger and tighter orders, more urgent jobs, overheads that grow with each level, product recalls and contamination events
- Quality audits every 5 shifts (grades A to D, with grants or reputation loss)
- 22 achievements, lifetime stats, and two endless upgrades after level 5 (Process excellence and Strain optimisation)
- Balance: a perfect test bot reaches the top level around shift 50; a strong human player around shift 70 to 85

### Earlier (v0.2.x)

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
| `og-image.jpg` | Share preview image for links |
| `MosquitoMission.apk` | Latest Android build (debug-signed, updated after each Android build). The menu shows a download button on Android browsers |
| `android/` | Android Studio project (landscape WebView wrapper). Its `assets/index.html` is a copy of the root `index.html` |

## Build and test

```
python3 src/build.py
pip install playwright && python3 -m playwright install chromium
python3 tests/play.py 6
python3 tests/tut.py
```

## Deploy

Cloudflare Pages is connected to the `main` branch. Framework preset None, no build command, output directory `/`. Every push to `main` redeploys.

## Android app

1. Copy `android/` to `C:\dev\MosquitoMission-android` (not OneDrive).
2. In Android Studio open the inner `MosquitoMission` folder (the one with `settings.gradle`).
3. After sync: Build > Generate App Bundles or APKs > Generate APKs. Output: `MosquitoMission_V<version>.apk`.
4. For each release copy the root `index.html` into `android/MosquitoMission/app/src/main/assets/` and bump `versionCode` and `versionName` in `app/build.gradle`.

To publish a new APK: build it in Android Studio, then replace `MosquitoMission.apk` in the repo root and push.
