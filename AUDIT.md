# AUDIT.md — Panellog, measured against the 15 December master guide

Audited 15 Dec 2026, 11:20 (+08), against the Master Guide for the AI Agent (Parts 1–5 rules, Part 6.4 product spec) that replaced the earlier prompts. Product 6.4: Car Inspection Tool. Live: https://panellog.onrender.com/ (index.html 182,107 bytes, plus sw.js and manifest.webmanifest).

This is the audit the guide asks for before the next feature: what works, what is weak, what is missing, what is blocked, and what data or decision is needed. Everything marked "verified" was run against the live host today, not recalled.

## 1. What works today (verified on the live host)

| Area | State | Evidence |
| --- | --- | --- |
| Guided photo slots | 11 fixed slots (front, rear, left, right, four corners, roof, interior, odometer) plus unlimited extras, tick per slot, retake, remove | test.mjs, test5.mjs |
| Video input | Pick a video, sample up to 14 moments, score sharpness and brightness, drop near-duplicates by 8×8 signature, keep the best four, assign each to a slot or an extra | test7.mjs |
| Per-image quality check | Laplacian variance and mean luma on a 320px copy; too dark (mean < 42 or dark share > 0.6) or blurry (variance < 30) gets a chip and a retake hint; never blocks | test5.mjs |
| Upload validation | image/* ≤ 25 MB, video/* ≤ 150 MB, import drops non-image data URLs, caps notes and extras | test7.mjs |
| Manual damage marking | Top-view panel map, tap/pointer/touch/keyboard (Enter, Space) on named focusable panels, part, type, severity, size in cm, photo, note, estimate | test6.mjs, diag.mjs |
| Body colour detection | Reads the body area of a guided shot, ignores very dark and blown pixels, reports HEX, RGB, share of pixels, closest of 169 colours by CIE Lab distance, manual override | test8.mjs, test8b.mjs |
| Colour list file | panellog-colours.json export and import, CSV paint-code import, duplicates ignored, 500 cap, survives reload | test9.mjs |
| Recolour preview | Colour-similarity mask, four finishes, before/after slider, PNG download | test10.mjs, test10b.mjs |
| Report | A4 print sheet, photo record, marked map, findings with editable estimates, damage index with its arithmetic printed, rate table by panel and type, privacy statement, per-finding photo evidence, comparison summary, signature lines | test11.mjs, test.mjs |
| Comparison | Follow-up inspections, panel-by-panel diff, new/worse/improved/unchanged/gone, pick any earlier record from history | test.mjs, test2.mjs |
| History search | Plate, make, model, variant, year, colour, VIN, odometer, customer, ref, inspector, workshop, location, notes, dates, currency, every finding's panel/type/severity, English and Bangla, all terms must match | test12.mjs |
| PWA and offline | Manifest, network-first service worker, online/offline indicator, app opens and starts an inspection with the network off | test13.mjs |
| Responsive | 10 widths × 2 orientations × 4 views plus the recolour sheet, live: no horizontal overflow, no control under 32px, no console errors | matrix-live.mjs |
| Local-first storage | IndexedDB with localStorage and memory fallbacks, autosave, export/import JSON with photos inside, CSV export | test.mjs, test4.mjs |

## 2. What is weak

1. **Nothing is detected.** Parts, damage and confidence do not exist as machine output. Every finding is typed by a person. This is the largest gap against 6.4 items 2 and 3.
2. **The recolour mask is a colour-similarity mask, not segmentation.** On a busy background or a two-tone car it grabs background. 6.4 item 5 asks for body panels only, which needs a real body mask.
3. **Colour detection samples a fixed central band.** It ignores glass and tyres by position, not by understanding, so a photo with the car off-centre can sample the wrong pixels.
4. **The colour database is inside the code, not a seeded `colors.json` file.** It also lacks the `brand` and `oem_code` fields the spec names, and the file is not shipped as its own artifact.
5. **The report has no part-by-part table with area per part** because there is no per-part area; the rate table is by panel and damage type instead.
6. **No plate or face blur, no EXIF/location stripping.** Photos are stored as captured.
7. **The report says "recorded by a person, not detected by AI".** That is true today and must change to "AI-assisted estimate, not a certified inspection" once detection exists, per Part 5.
8. **Flow is four steps (Details, Photos, Mark damage, Compare, Report), not the Upload → Review → Report flow 6.4 item 7 asks for.**
9. **Quality gates in Part 2 that are not met yet:** no Lighthouse numbers, no Playwright device matrix (tests are puppeteer-core in desktop Chrome), no SECURITY.md, no REST API/API keys/webhooks/CSV import for clients, no real iOS Safari, Firefox, Edge or Samsung Internet runs, no screen-reader pass, no 200% zoom pass.
10. **Language:** every label is bilingual at once; there is no language switch.
11. **No training material:** no `train.md`, no training scripts, no labelled test set, so no precision/recall numbers exist to report.

## 3. Missing against 6.4, item by item

| 6.4 item | Missing part | Blocked or buildable now |
| --- | --- | --- |
| 1 Input | Drag-and-drop on desktop, camera capture already works; quality check exists | Buildable |
| 2 Car understanding | Part detection with an area per part | Blocked on a model (see §4) |
| 3 Damage inspection | Damage type, location, confidence, damage area as % of part, severity, total % per part, overall score from AI, merging the same damage across photos, confirm/edit/delete | Blocked on a model; the confirm/edit/delete half exists by hand |
| 4 Colour detection | Seeded `colors.json` with id, name, family, HEX, finish, brand, oem_code, ≥150 colours, marked generic, CSV import | Buildable now (data reorganisation, no model) |
| 5 Colour preview | Body-panel-only mask | Partly blocked; colour mask today, true panel mask needs a segmentation model |
| 6 Report | Part-by-part table, PDF export button, language switch, share | Mostly buildable now |
| 7 Simple UI | Upload → Review → Report single flow | Buildable now |
| Offline/online | On-device ONNX inference, models cached by the service worker, optional sync | Blocked on models; the PWA and offline storage exist |
| Privacy | Plate and face blur by default and switchable, strip location data before sharing, "AI-assisted estimate, not a certified inspection" | Blur and stripping buildable now; the report line waits on detection |
| Testing | Small real-photo test set, precision and recall, damage-area error | Blocked on models and on the test set |

## 4. Feasibility, stated plainly

What on-device detection needs, and where each piece stands as of 15 Dec:

- **Dataset licence: settled, by me, not the owner.** CarDD is rejected: its licence says the user "must first obtain prior consent from the PIC Lab" and that "any commercial use of the dataset should be authorized by the PIC Lab first". Roboflow's "Car Damages Segmentation" by AI Proyect (CC BY 4.0, 1.8k images, 11 damage classes) and "car-parts-segmentation" by haty (CC BY 4.0, 2.8k images, 21 part classes) both allow commercial use with attribution. Those two are the plan. The attribution line that has to ship with any weights is written in train.md section 5.
- **Compute: free only.** The owner cannot pay, so no GPU is rented. A free Colab T4 session is enough to train a small YOLOv8n-seg at 640px on a couple of thousand images at a low epoch count, which is enough to learn whether the approach works. It is not enough for a production model or a reliable area estimate, and that limit is stated rather than worked around.
- **What this sandbox cannot do.** No GPU, no dataset download, no ultralytics install. So no model has been trained here, and **no precision or recall number exists yet**. The scripts, class lists and evaluation harness are written and syntax-checked; they have not been run. A number quoted from them today would be a fixture, not a measurement.
- **Evaluation provenance.** Metrics will be measured on each dataset's own Roboflow `test` split, named in the report with the dataset and version. Those photos are stock and workshop images, not Malaysian cars on a phone in a workshop yard, so a good number proves the pipeline works and does not prove it works on his customers' cars. Both are said plainly.
- **Runtime.** onnxruntime-web is a several-megabyte WASM/JS asset that cannot be inlined in the single HTML file. It ships as files beside index.html and is cached by the existing service worker, the same way colors.json is. That part is buildable before any weights exist, with the UI saying "no model loaded" until they do.
- **What I will not do.** Ship a fake detector, a random or heuristic "confidence", or a screenshot of a model that does not run. If free compute cannot produce a model worth shipping, the product stays a careful manual tool with the honest colour work, and FINAL_REPORT.md says so as a limit rather than a request for money.

## 5. Keep, improve, replace

- **Keep:** the panel map and its accessibility work, the quality checks, video frame extraction, storage and export, the report structure and print sheet, the colour engine and list import, the PWA, the search, the bilingual labels.
- **Improve in place:** colour detection sampling, the recolour mask, the colour database file shape, the report's part table, the flow (fold the four steps into Upload → Review → Report without losing the ability to jump around).
- **Replace:** nothing wholesale. The report's "no AI" declaration becomes conditional on whether a model is loaded, which is the honest version of both states.

## 6. Order of work from here

1. `colors.json` as a real seeded file with the spec's fields, loaded at runtime, ≥150 colours, all generic, CSV import kept. (Buildable now.)
2. Plate and face blur, default on and switchable, plus location stripping on export and share. (Buildable now.)
3. Report: part-by-part table, PDF export button, language switch, and the "AI-assisted estimate, not a certified inspection" line wired to model state. (Buildable now.)
4. Model groundwork: `train.md`, training and export scripts, onnxruntime-web loading with the service worker caching, a clear "no model loaded" state, and a small labelled test set harness that reports precision, recall and area error when weights exist. (Buildable now, produces no detections.)
5. Models: datasets and licences settled (Roboflow CC BY 4.0, CarDD rejected), scripts written, training to run on free Colab compute, then part segmentation, damage detection and the body mask for recolour. No owner decision needed and no money involved.
6. Quality-gate work that is independent of models: Lighthouse, Playwright device matrix, SECURITY.md, zoom and screen-reader passes.
7. `FINAL_REPORT.md` at the end, per Part 7.

## 7. Honesty rules this project follows

- A feature is done when it is built, tested on the live host, committed and in PROGRESS.md. Not before.
- Every claim in these documents has a test or a measured number behind it, or it is labelled as not done.
- Blocked items are named with exactly what is missing, and the parts that do not depend on them still get built.
- No invented OEM codes, no invented prices, no invented precision figures, no mocked detector.
