# AUDIT.md — Panellog, before the new spec

Written 15 Dec 2026, 04:45 (+08). Method: read the sources in `/downloads/build` (shell.html, app.css, app.js, build.mjs), the built artifact `/downloads/index.html`, the repo `akiburrahman524-cyber/panellog`, the live copy at https://panellog.onrender.com/, and re-ran the six test scripts against the current build. Nothing below is from memory.

Scope of the existing draft: a hand-recorded car damage inspector. A person takes 11 guided photos, taps damage onto a top-view panel map, records part, type, severity, size, photo and an estimate, compares two inspections, and prints an A4 report. No automation of any kind.

---

## 1. What works today (verified)

| Area | State | Evidence |
| --- | --- | --- |
| Guided photo slots | 11 fixed slots with progress count, tick, retake, remove, camera or gallery sheet | test.mjs, test2.mjs |
| Vehicle and inspection details | 17 fields, Malaysian state list, 6 currencies, plate auto-uppercase | test.mjs |
| Damage marking | 29-panel schematic map, tap to place a marker, 6 damage types, 3 severities, size in cm, note, estimate, photo per finding | test.mjs |
| Findings list | numbered, edit, delete with confirmation | test3.mjs |
| Comparison | follow-up copies vehicle and earlier findings, matches panel + type + nearest marker, new / worse / improved / unchanged / not recorded, photos side by side, colour-coded map, odometer delta | test.mjs |
| Report | A4 print sheet: vehicle, inspection, 11-shot record, marked map, findings table with editable estimates and total, photo evidence, comparison, notes, declaration, signatures, report ref | test.mjs, live2.mjs |
| Storage | IndexedDB with localStorage and memory fallbacks, visible storage state, autosave | test.mjs, test2.mjs |
| Export / import | JSON inspection file with photos inside, export all, merge on import, CSV of findings | test2.mjs, test4.mjs |
| Theme | light and dark, system default, header toggle, remembered, print forced to light | verify.mjs |
| Responsive | no horizontal scroll 320–2560 plus landscape 844×390, touch targets ≥44px on phones | audit.mjs |
| Live deploy | Render static site, served bytes equal the build (md5 60b6d4…) | live2.mjs |

## 2. What is weak

1. **All inspection work is manual.** Nothing reads the photo. Against the new spec this is the central gap, not a detail.
2. **No image quality check.** A dark, blurry or cropped photo is accepted silently and shows up in the report as evidence.
3. **Damage location is schematic, not photographic.** A marker sits on a drawing of a car; there is no box or mask on the actual photo.
4. **The part list is a fixed taxonomy of 29 panels**, not a segmentation of the car in the image.
5. **Damage types are 6** (scratch, dent, crack, rust, missing, paint). The spec lists 10.
6. **Estimates are one free number per finding.** No price table by part and damage type, no currency price book.
7. **PDF comes from the browser print sheet.** There is no in-app PDF generator and no share link or share image.
8. **No history screen as such.** The home list is a plain list with a text filter; there is no search across findings, no side-by-side history browser beyond the two-record comparison.
9. **No PWA.** No manifest, no service worker, no offline cache for the hosted copy. Opening the file from disk works offline; the URL does not.
10. **No online/offline indicator** and no sync or backup of any kind.
11. **No privacy handling of the photo itself.** Images are re-encoded through a canvas, which drops EXIF and GPS, but number plates and faces are not blurred.
12. **Import validation is shallow.** It checks id, vehicle object and damages array, and then trusts the rest, including image data URLs. A hostile file could carry a huge string or a non-image data URL.
13. **Bilingual is static.** Every label carries Bangla, but there is no language switch.
14. **Test depth.** Six end-to-end scripts on one browser engine, width emulation only. No Playwright device matrix, no Lighthouse numbers, no unit tests.
15. **No SECURITY.md, no AUDIT.md until now, no FINAL_REPORT.md.**

## 3. What is missing against the spec, feature by feature

| Spec feature | Present? | Note |
| --- | --- | --- |
| 1 Input: many photos, guided slots | Partial | 11 slots exist, no "add more" free slots |
| 1 Input: video upload, best-frame extraction | Missing | |
| 1 Input: per-image quality check | Missing | |
| 2 Car understanding: part segmentation | Missing | Needs a model |
| 3 Damage detection, boxes/masks, confidence, % of part | Missing | Needs a model |
| 3 De-duplication across photos | Missing | Depends on detection |
| 3 User confirm / edit / add / delete findings | Works | Manual path already does this |
| 4 Colour detection, HEX/RGB, closest match | Missing | Buildable without a model |
| 4 colors.json, 150+ colours, CSV import | Missing | Buildable |
| 5 Recolour preview, finish, before/after, download | Missing | Buildable with a mask; mask quality is the limit |
| 6 Report: summary, part table, colour, score | Partial | Table and photos exist; colour and score do not |
| 6 Repair cost table by part and type, currency | Partial | One amount per finding only |
| 6 PDF export, share link or image | Partial | Print-to-PDF only |
| 6 History with search and compare | Partial | List + filter + two-record compare |
| 7 One flow Upload → Review → Report | Partial | Four steps: photos, damage, compare, report |
| Offline: PWA, service worker, IndexedDB | Partial | IndexedDB yes, PWA no |
| Online: sync, backup, share links | Missing | |
| Online/offline indicator | Missing | |
| AI models: ONNX, quantised, train.md | Missing | Blocked, see below |
| Privacy: plate and face blur | Missing | EXIF is already stripped by canvas re-encode |
| Testing: real photos, night, rain, offline, devices | Missing | |

## 4. Feasibility in this environment, stated plainly

**Buildable now, no model needed:** guided slots plus "add more", per-image quality check (sharpness by variance of a Laplacian, exposure by luminance histogram, framing by edge coverage), video frame extraction (decode in a hidden video element, score frames on sharpness and brightness, drop near-duplicates), colour detection (sample the body region, reject dark glass/tyre clusters and low-saturation shadow pixels, take the median, convert to HEX/RGB/HSV and match to the database), colors.json with 150+ generic colours plus CSV import, recolour preview with a manual body mask and hue-preserving luminance (gloss/matte/metallic/pearl as tone curves), before/after slider, download of the preview, part-by-part table and damage score from the manual findings, editable price table by part and type with currency, history search and compare, PWA shell with manifest and service worker plus IndexedDB, online/offline indicator, plate and face blur as a manual "tap to blur" tool with an automatic suggestion, and honest labelling everywhere.

**Blocked in this environment, and I will not fake it:** automatic damage detection and car-part segmentation.
What is missing, concretely:
1. Model weights. There is no car-damage or car-parts ONNX model in this environment, and no trained checkpoint to export. Training one needs a Python ML stack with PyTorch and ultralytics, a GPU or many CPU hours, and a labelled dataset. This sandbox has Python standard library only, no ML packages, and no GPU.
2. Dataset licence. CarDD is research-use and redistribution of derived weights is restricted; Roboflow datasets carry per-dataset licences. Using either needs a licence decision by the owner, not by me.
3. Runtime. onnxruntime-web is a multi-megabyte wasm asset that cannot be inlined into the current single-file build without a deliberate change to ship assets beside it.
4. Accuracy claims. Without a labelled test set I cannot report precision, recall or damage-area error, and the spec asks for exactly those numbers. Reporting them from an unlabelled set would be invention.

Consequence: damage findings stay hand-entered, and any automatic check I add is labelled as a heuristic ("colour estimate", "photo quality"), never as detection. The report keeps its existing line that findings were recorded by a person, not detected by AI.

## 5. Keep, improve, replace

Keep and extend (no rewrite): the inspection data model, the storage layer with fallbacks, the 29-panel schematic and part taxonomy, the report layout and print CSS, the comparison engine, JSON export/import, the theme system, the responsive shell, the six test scripts.
Improve in place: photo slots gain an "add more" slot and a quality check; damage types extend from 6 to 10; the findings table gains part/type pricing; the report gains colour, score and privacy lines; the home list becomes a history view with search.
Add as new modules inside the same files: colour detection and colors.json, recolour canvas, video frame picker, PWA manifest and service worker (two new small files beside index.html, which the spec's offline requirement needs), online/offline indicator, blur tool.
Replace only if it fails a gate: nothing currently qualifies.

## 6. Order of work from here

1. This audit (done), committed with PROGRESS.md updated.
2. Input: "add more" slots, per-image quality check, video frame extraction, upload validation hardening.
3. Colour detection plus colors.json (150+) and CSV import.
4. Recolour preview with mask, finishes, before/after, download.
5. Report: colour block, damage score, price table by part and type, currency, privacy lines, share image.
6. History: search across plates, models, findings and dates; compare from history.
7. PWA: manifest, service worker, offline cache, online/offline indicator.
8. Plate and face blur.
9. Model work: blocked until weights, a licence decision and a runtime decision exist. Documented in PROGRESS.md as a blocker, with the exact list above.

## 7. Honesty rules this project will follow

- Nothing is called detected, measured or verified unless it was.
- Every automatic value shows what it is based on and how confident it is, and the user can override it.
- The report always carries: findings recorded by a person, colour estimated from a photo, "AI-assisted estimate, not a certified inspection" where any automatic value is used.
- Blocked work is listed as blocked, with the missing pieces named.
