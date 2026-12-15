# Panellog — Car Damage Inspector

Free, no-signup browser tool for recording car damage by hand: guided photos, panel-by-panel marking, comparison against an earlier inspection, and a printable A4 report. Everything stays in the browser. No account, no server, no AI detection.

Live: https://panellog.onrender.com/
Repo: https://github.com/akiburrahman524-cyber/panellog (public, index.html + README.md)
Owner: Akibur Rahman. Language: English with Bangla labels. Malaysia first (MYR default, Malaysian states, Malaysian plate hint).

Last updated: 15 Dec 2026, 12:34 (+08).

---

## 1. What exists today (verified on disk, not from memory)

| Path | What it is | Size |
| --- | --- | --- |
| `/downloads/build/shell.html` | HTML shell: head, header, step nav, view container, theme bootstrap script | 60 lines |
| `/downloads/build/app.css` | All styles: tokens, light + dark themes, print sheet, responsive rules | 496 lines |
| `/downloads/build/app.js` | Whole app: storage, routing, views, comparison, report, export/import, theme | 1,103 lines |
| `/downloads/build/build.mjs` | Inlines CSS and JS into one HTML file | 9 lines |
| `/downloads/index.html` | Built artifact, single file, 200,164 bytes | 200,164 B |
| `/downloads/build/test.mjs` | Desktop flow test (create, photos, findings, report, follow-up, compare, reload, export) | — |
| `/downloads/build/test2.mjs` | Phone flow at 390/320, touch tap, export, delete, import round trip | — |
| `/downloads/build/test3.mjs` | Edge cases: empty report, long text, currency switch, finding delete | — |
| `/downloads/build/audit.mjs` | Width sweep 320–2560 + landscape, overflow and tap-target scan | — |
| `/downloads/build/verify.mjs` | Dark mode: toggle, persistence, dark overflow sweep, dark print | — |
| `/downloads/build/live.mjs`, `live2.mjs` | Live-site checks against the Render URL | — |
| `/downloads/build/test4.mjs` | CSV export: file written, quoting, total row | — |
| `/downloads/build/test5.mjs` | Photo quality check, retake warning, add-more slot, extra photo in the report | — |
| `/downloads/build/test6.mjs` | Panel map activation by pointer, touch, keyboard Enter, keyboard Space and real mouse click, plus marker click edits | — |
| `/downloads/build/diag.mjs` | Event-sequence probe for the panel map (run against local or live) | — |
| `/downloads/build/test7.mjs` | Video upload, best-frame picking, destination assignment, report inclusion, and refusal of a non-image upload | — |
| `/downloads/build/test8.mjs` | Body colour estimate from a navy test photo, closest database match, manual override, report colour row | — |
| `/downloads/build/test8b.mjs` | Red test photo at 390px, hex in the red range, colour survives reload, no overflow | — |
| `/downloads/build/test13.mjs` | PWA: manifest linked and parsed, embedded SVG icon, service worker registers and activates, online/offline indicator, offline reload still opens the app and can start an inspection | — |
| `/downloads/build/manifest.webmanifest`, `sw.js` | Shipped beside index.html: web app manifest and the network-first service worker | — |
| `/downloads/build/test12.mjs` | History search: empty box lists all, model, customer, plate, panel name, damage type, two-word AND, date year, no-match message and empty state, Bangla panel label | — |
| `/downloads/build/test11.mjs` | Report: damage score and its printed rule, price table by panel and damage type with editable unit price, subtotal and rate total, privacy statement, unit price surviving a reload, summary image download, no overflow at 390px | — |
| `/downloads/build/matrix-live.mjs` | Full responsive matrix against a host: 10 widths x 2 orientations x 4 views plus the recolour sheet, checking overflow, control size and console errors | — |
| `/downloads/build/test10.mjs` | Recolour preview: canvas drawn, body recoloured on the after half, original kept on the before half, sky untouched, split slider, four finishes differ, PNG download | — |
| `/downloads/build/test10b.mjs` | Recolour preview at 390px: sheet opens, canvas fits, no horizontal overflow | — |
| `/downloads/build/test9.mjs` | Colour list export as panellog-colours.json, CSV import of paint codes with a quoted name and one bad row, duplicate protection, JSON round trip, survival after reload | — |
| `/downloads/build/test-navy.jpg`, `test-red.jpg` | Synthetic body-colour fixtures for the colour tests | — |
| `/downloads/build/AUDIT.md` | Audit of the current build against the 15 Dec master guide (Parts 1-5 gates and the 6.4 product spec), with the model blocker and the data needed | — |
| `/downloads/build/colors.json` | The seeded colour database the app loads at runtime: 169 colours, fields id, name, family, hex, finish, brand, oem_code, every one marked generic, no OEM codes | 34,002 B |
| `/downloads/build/train.md` | Model plan: the two datasets and their licences, the free Colab T4 route, the ONNX export and the evaluation step, and what the numbers will and will not prove | 8,114 B |
| `/downloads/build/train/prepare_dataset.py`, `train_yolo_seg.py`, `export_onnx.py`, `evaluate_onnx.py`, `classes-damage.yaml`, `classes-parts.yaml` | Training, export and evaluation scripts plus class lists. Written and syntax-checked, never run: no GPU, no dataset and no ultralytics on this machine | — |
| `/downloads/build/capture-doc.mjs` | Capture script for the guide: drives the live site at 390px in Bangla mode and writes 17 screenshots | — |
| `/downloads/doc/panellog-guide-bn.html` | Source of the Bangla A to Z guide, A5 print stylesheet, 16 sections | 39,576 B |
| `/downloads/Panellog-guide-Bangla-2026-12-15.pdf` | The A to Z guide, A5, 16 pages, Bangla with English technical terms, dated on the cover | 2,215,524 B |
| `/downloads/build/test17.mjs` | Language switch: three states, English-only hides every Bangla label on the page, Bangla-only drops the English, a view built after the switch follows it, the choice survives a reload, switching back restores both | — |
| `/downloads/build/test16.mjs` | Report part-by-part table: one row per part, worst first, findings counted, estimates added, manual wording kept while no model is loaded, AI wording absent, print or save-as-PDF action present | — |
| `/downloads/build/test15.mjs` | Blur tool: sheet offers it, editor opens, dragging marks a box, applying writes a new photo, the record flags the hidden area, the pixels inside the box change, the report states it, and stored photos carry no EXIF or GPS | — |
| `/downloads/build/test14.mjs` | Colour database: file served and parsed, at least 150 colours, spec fields present, all generic, no invented codes, picker filled from the file, export carries brand and oem_code, inlined fallback when the file is blocked | — |
| `/downloads/build/HOSTING.md` | Monthly cost per service, checked from the providers' pricing pages on 15 Dec, with the decision the owner has to make | — |
| `/downloads/build/audit/`, `dark/`, `shots/` | Screenshots and PDFs produced by those runs | — |

Repo contents: `README.md` (55 B) and `index.html` (112,365 B). The live site serves byte-identical content (md5 matches the build).

There was no PROGRESS.md before this file. There is no local git repository: the repo on GitHub is the only version history, updated by web commits.

## 2. Feature status

Built and tested:
1. Vehicle and inspection details (plate, make, model, variant, year, colour, VIN, odometer, date, inspector, workshop, location, state, customer, phone, job ref, currency, notes).
2. Guided capture: 11 fixed shots, progress count, tick per frame, retake, remove, tap-to-add sheet with camera or gallery, plus unlimited "add more" slots that appear in the report as Extra 1, Extra 2.
2b. Video input: pick a video, the app samples up to 14 moments, scores each frame on sharpness and brightness, drops near-duplicates (8x8 signature comparison), keeps the best four and offers them with a destination each (an empty guided slot or an extra). Tested with a 7-second clip in test7.mjs.
2c. Upload validation: photos must be image/* under 25 MB, videos video/* under 150 MB, and an import drops any shot or damage photo that is not a base64 image data URL, caps notes and extra slots. A wrong file type now says why instead of failing silently.

Free, no-signup browser tool for recording car damage by hand: guided photos, panel-by-panel marking, comparison against an earlier inspection, and a printable A4 report. Everything stays in the browser. No account, no server, no AI detection.

Live: https://panellog.onrender.com/
Repo: https://github.com/akiburrahman524-cyber/panellog (public, index.html + README.md)
Owner: Akibur Rahman. Language: English with Bangla labels. Malaysia first (MYR default, Malaysian states, Malaysian plate hint).

Last updated: 15 Dec 2026, 12:34 (+08).

---

## 1. What exists today (verified on disk, not from memory)

| Path | What it is | Size |
| --- | --- | --- |
| `/downloads/build/shell.html` | HTML shell: head, header, step nav, view container, theme bootstrap script | 60 lines |
| `/downloads/build/app.css` | All styles: tokens, light + dark themes, print sheet, responsive rules | 496 lines |
| `/downloads/build/app.js` | Whole app: storage, routing, views, comparison, report, export/import, theme | 1,103 lines |
| `/downloads/build/build.mjs` | Inlines CSS and JS into one HTML file | 9 lines |
| `/downloads/index.html` | Built artifact, single file, 200,164 bytes | 200,164 B |
| `/downloads/build/test.mjs` | Desktop flow test (create, photos, findings, report, follow-up, compare, reload, export) | — |
| `/downloads/build/test2.mjs` | Phone flow at 390/320, touch tap, export, delete, import round trip | — |
| `/downloads/build/test3.mjs` | Edge cases: empty report, long text, currency switch, finding delete | — |
| `/downloads/build/audit.mjs` | Width sweep 320–2560 + landscape, overflow and tap-target scan | — |
| `/downloads/build/verify.mjs` | Dark mode: toggle, persistence, dark overflow sweep, dark print | — |
| `/downloads/build/live.mjs`, `live2.mjs` | Live-site checks against the Render URL | — |
| `/downloads/build/test4.mjs` | CSV export: file written, quoting, total row | — |
| `/downloads/build/test5.mjs` | Photo quality check, retake warning, add-more slot, extra photo in the report | — |
| `/downloads/build/test6.mjs` | Panel map activation by pointer, touch, keyboard Enter, keyboard Space and real mouse click, plus marker click edits | — |
| `/downloads/build/diag.mjs` | Event-sequence probe for the panel map (run against local or live) | — |
| `/downloads/build/test7.mjs` | Video upload, best-frame picking, destination assignment, report inclusion, and refusal of a non-image upload | — |
| `/downloads/build/test8.mjs` | Body colour estimate from a navy test photo, closest database match, manual override, report colour row | — |
| `/downloads/build/test8b.mjs` | Red test photo at 390px, hex in the red range, colour survives reload, no overflow | — |
| `/downloads/build/test13.mjs` | PWA: manifest linked and parsed, embedded SVG icon, service worker registers and activates, online/offline indicator, offline reload still opens the app and can start an inspection | — |
| `/downloads/build/manifest.webmanifest`, `sw.js` | Shipped beside index.html: web app manifest and the network-first service worker | — |
| `/downloads/build/test12.mjs` | History search: empty box lists all, model, customer, plate, panel name, damage type, two-word AND, date year, no-match message and empty state, Bangla panel label | — |
| `/downloads/build/test11.mjs` | Report: damage score and its printed rule, price table by panel and damage type with editable unit price, subtotal and rate total, privacy statement, unit price surviving a reload, summary image download, no overflow at 390px | — |
| `/downloads/build/matrix-live.mjs` | Full responsive matrix against a host: 10 widths x 2 orientations x 4 views plus the recolour sheet, checking overflow, control size and console errors | — |
| `/downloads/build/test10.mjs` | Recolour preview: canvas drawn, body recoloured on the after half, original kept on the before half, sky untouched, split slider, four finishes differ, PNG download | — |
| `/downloads/build/test10b.mjs` | Recolour preview at 390px: sheet opens, canvas fits, no horizontal overflow | — |
| `/downloads/build/test9.mjs` | Colour list export as panellog-colours.json, CSV import of paint codes with a quoted name and one bad row, duplicate protection, JSON round trip, survival after reload | — |
| `/downloads/build/test-navy.jpg`, `test-red.jpg` | Synthetic body-colour fixtures for the colour tests | — |
| `/downloads/build/AUDIT.md` | Audit of the current build against the 15 Dec master guide (Parts 1-5 gates and the 6.4 product spec), with the model blocker and the data needed | — |
| `/downloads/build/colors.json` | The seeded colour database the app loads at runtime: 169 colours, fields id, name, family, hex, finish, brand, oem_code, every one marked generic, no OEM codes | 34,002 B |
| `/downloads/build/train.md` | Model plan: the two datasets and their licences, the free Colab T4 route, the ONNX export and the evaluation step, and what the numbers will and will not prove | 8,114 B |
| `/downloads/build/train/prepare_dataset.py`, `train_yolo_seg.py`, `export_onnx.py`, `evaluate_onnx.py`, `classes-damage.yaml`, `classes-parts.yaml` | Training, export and evaluation scripts plus class lists. Written and syntax-checked, never run: no GPU, no dataset and no ultralytics on this machine | — |
| `/downloads/build/capture-doc.mjs` | Capture script for the guide: drives the live site at 390px in Bangla mode and writes 17 screenshots | — |
| `/downloads/doc/panellog-guide-bn.html` | Source of the Bangla A to Z guide, A5 print stylesheet, 16 sections | 39,576 B |
| `/downloads/Panellog-guide-Bangla-2026-12-15.pdf` | The A to Z guide, A5, 16 pages, Bangla with English technical terms, dated on the cover | 2,215,524 B |
| `/downloads/build/test17.mjs` | Language switch: three states, English-only hides every Bangla label on the page, Bangla-only drops the English, a view built after the switch follows it, the choice survives a reload, switching back restores both | — |
| `/downloads/build/test16.mjs` | Report part-by-part table: one row per part, worst first, findings counted, estimates added, manual wording kept while no model is loaded, AI wording absent, print or save-as-PDF action present | — |
| `/downloads/build/test15.mjs` | Blur tool: sheet offers it, editor opens, dragging marks a box, applying writes a new photo, the record flags the hidden area, the pixels inside the box change, the report states it, and stored photos carry no EXIF or GPS | — |
| `/downloads/build/test14.mjs` | Colour database: file served and parsed, at least 150 colours, spec fields present, all generic, no invented codes, picker filled from the file, export carries brand and oem_code, inlined fallback when the file is blocked | — |
| `/downloads/build/HOSTING.md` | Monthly cost per service, checked from the providers' pricing pages on 15 Dec, with the decision the owner has to make | — |
| `/downloads/build/audit/`, `dark/`, `shots/` | Screenshots and PDFs produced by those runs | — |

Repo contents: `README.md` (55 B) and `index.html` (112,365 B). The live site serves byte-identical content (md5 matches the build).

There was no PROGRESS.md before this file. There is no local git repository: the repo on GitHub is the only version history, updated by web commits.

## 2. Feature status

Built and tested:
1. Vehicle and inspection details (plate, make, model, variant, year, colour, VIN, odometer, date, inspector, workshop, location, state, customer, phone, job ref, currency, notes).
2. Guided capture: 11 fixed shots, progress count, tick per frame, retake, remove, tap-to-add sheet with camera or gallery, plus unlimited "add more" slots that appear in the report as Extra 1, Extra 2.
2b. Video input: pick a video, the app samples up to 14 moments, scores each frame on sharpness and brightness, drops near-duplicates (8x8 signature comparison), keeps the best four and offers them with a destination each (an empty guided slot or an extra). Tested with a 7-second clip in test7.mjs.
2c. Upload validation: photos must be image/* under 25 MB, videos video/* under 150 MB, and an import drops any shot or damage photo that is not a base64 image data URL, caps notes and extra slots. A wrong file type now says why instead of failing silently.
2a. Per-image quality check on every photo: sharpness (Laplacian variance on a 320px copy) and brightness (mean luma plus dark-pixel share). A weak photo gets a chip on the frame ("Too dark", "Blurry", "Dark · blurry"), a count in the capture header, and a retake hint in the photo sheet. Measured, not guessed, and it only warns: the photo is still kept.
2d. Body colour detection: reads the body panel area (centre 25-75% by 28-72%) of any guided shot, bins pixels by hue, saturation and value, drops very dark and blown-white pixels, averages the dominant bin, and reports HEX, RGB, the share of sampled pixels it used, and the closest entry in a 169-colour table by CIE Lab distance. The estimate is labelled "estimated from photo" and can be replaced at any time by picking a colour by hand from the same table. The estimate is stored with the inspection, so it survives a reload, and it prints in the report as a swatch, name and hex. Tested in test8.mjs and test8b.mjs: a navy body reads Deep Blue #1F3A69 (difference 2.4), a red body reads in the red family with a hex whose red channel dominates.
2e. Colour list file and paint-code import: "Save colours" writes panellog-colours.json with every entry (name, family, hex, finish, generic flag, code). "Import colours" takes that JSON back, or a CSV of paint codes with name and hex columns plus optional family, finish and code. Rows without a valid name and hex are skipped and the count is reported. Duplicates are ignored, the list is capped at 500 imported entries, and imported colours are stored in the browser, so they survive a reload. Nothing is invented: every imported entry is marked generic unless the file says otherwise, and the file carries whatever code the importer supplied. Tested in test9.mjs.
2f. Recolour preview: pick a guided shot, a new colour and a finish (gloss, matte, metallic, pearl), and the app draws a before/after canvas with a draggable split, then downloads it as a PNG. The mask follows the measured body colour: a pixel is treated as body when its colour sits within 30 units of the body colour in CIE Lab, so glass, tyres, the road and the sky are left alone. It is a colour-similarity mask, not segmentation, and the sheet says so in words; nothing from the preview is saved into the inspection. Tested in test10.mjs and test10b.mjs.
3. Damage marking: top-view panel map, tap a panel to place a marker, part, damage type (scratch, dent, crack, rust, missing, paint), severity, length and width in cm, photo of that spot, note, estimate.
3a. The panel map answers to every input path through one handler: click, pointerdown/up, touchstart/end, and keyboard Enter or Space on a focused panel. Every panel is a named, focusable button (role=button, aria-label, tabindex=0, one tab stop per part) with a visible focus ring, so the diagram works without a mouse or by screen reader. A 320ms guard stops a pointerup and its own click opening the editor twice. Tapping a marker edits that finding instead of creating a new one. Verified in test6.mjs and by diag.mjs on both the local file and the live host.
4. Findings list: numbered, editable, deletable with confirmation.
5. Follow-up inspection: copies vehicle details and earlier findings for review, links to the previous record.
6. Comparison: matches on panel + damage type + nearest marker, shows new, worse, improved, unchanged, not recorded now, side by side with both photos, colour-coded map, odometer change.
7. Report: A4 print sheet with vehicle and inspection blocks, 11-shot photo record, marked panel map with legend, findings table with editable estimate per item and total, photo evidence per finding, comparison summary, notes, declaration that findings were recorded by a person and not by AI, signature lines, report reference, print footer.
8. Local storage: IndexedDB with localStorage and in-memory fallbacks, visible storage state, autosave, saved timestamp.
9. Export and import of an inspection file (JSON with photos inside), export all, merge on import, plus CSV export of findings with a total row (added 15 Dec, tested in test4.mjs).
10. Light and dark theme, system default plus a header toggle remembered in localStorage, print forced to light tokens.
11. Responsive layout from 320px to 2560px, phone-first, report tables stacked below 560px. Measured on the live host at 320, 375, 390, 414, 768, 820, 1024, 1280, 1440 and 1920 in both orientations (20 viewport combinations, 4 views each plus the recolour sheet): no horizontal overflow, no control under 32px, no console errors. That is width emulation in desktop Chrome, not real iOS or Android devices, and it checks overflow, control size and errors rather than pixel-level layout.
12. Report additions: a damage index out of 100 with the exact rule and the working for that car printed beside it (minor 6, moderate 12, severe 20 points, times 1 + min(1.5, log10(area cm2)/2) when a size is measured, then 100 minus the total), a rate table by panel and damage type where a typed rate is written onto every finding in that row so the single total on the page always matches, a plain statement of where the record lives (this browser, no account, no upload), and a shareable 1080x1350 summary image with plate, damage index, finding count, the same total and photos. The index is a working comparison number, not a market valuation, and the report says so. There is exactly one money total on the report; an earlier draft carried two that disagreed, which was fixed on 15 Dec after review.

Not built (listed, not claimed):
- No automated detection of any kind, by design; the report says so.
- No REST API, webhooks, or CSV/Excel import. Only the JSON inspection file.
- No PWA: no manifest, no service worker, no install prompt. It works offline once open from disk, but there is no offline cache for the hosted copy.
- No SECURITY.md and no formal OWASP review.
- No Playwright suite. All automated tests use puppeteer-core against the installed Chrome. Device coverage is width emulation, not real device profiles.
- No Lighthouse run. No performance numbers recorded.
- No unit test framework; logic is covered by the end-to-end scripts above.
- No roles, accounts, server-side validation, CSRF, cookies or headers: the app has no server and no accounts, so those gates do not apply as written.
- No Bengali/English toggle: every label is bilingual at once.

## 3. Test evidence (what actually ran)

| Run | Result |
| --- | --- |
| test.mjs (desktop 1280) | all checks pass, 0 console errors |
| test2.mjs (phone 390 and 320) | all checks pass, no sideways scroll, import restored record with photos |
| test3.mjs (edge cases) | all checks pass after fixes: long plate and 600-char note no longer overflow, delete button present, currency switch re-renders totals |
| audit.mjs (320, 375, 390, 414, 768, 820, 1024, 1280, 1440, 1920, 2560 + landscape 844×390) | no horizontal scroll on any view at any width, no tap target under 32px, 0 console errors |
| verify.mjs (dark mode) | toggle works, survives reload, no overflow at 320–1920, print PDF stays white |
| test8.mjs (desktop 1280) | colour block present, 169 colours in the picker, estimate names a hex and a closest match, swatch takes the colour, manual pick overrides, report carries it, 0 console errors |
| test8b.mjs (phone 390) | red body reads in the red family, hex red-dominant, colour survives reload, no horizontal overflow, 0 console errors |
| test11.mjs (1280 and 390) | damage score shown with its rule and the printed working reproducing the printed score, rate table rows per panel and damage type, a row with no rate says so, a typed rate writes onto the finding and the single total adds up (RM 700 in the fixture), rate survives reload, privacy statement present, summary image downloads as a PNG over 10 KB, no overflow at 390px, 0 console errors |
| matrix-live.mjs (live host, 20 viewport combinations) | all clean: no horizontal overflow on home, capture, damage, report or the recolour sheet; no control under 32px; no console errors |
| live.mjs, live2.mjs (Render URL) | 200, served bytes equal the build, 11 frames tappable, record survives reload, print fires, theme toggles and persists, no overflow 320–1440, 0 console errors |

Known failures fixed during this work: home toolbar overflow at 320px; findings table needing sideways scroll on phones; tap targets under 44px; inputs under 16px; report section page-break waste; estimate column showing no currency.

## 4. Blockers and placeholders

- Deploying needs a GitHub web commit (no local git, no push token). Each update is a commit through the GitHub UI, then Render auto-deploys.
- The repo is public because a free Render static site builds from a public repo. Making it private needs the Render GitHub app connected to this one repo.

## 5. Next tasks, in order (re-set by the master guide of 15 Dec 11:17)

The guide of 15 Dec replaces the earlier prompts; where rules conflict, Part 1 wins. It says the first draft was weak, so AUDIT.md was rewritten against it first (done, 15 Dec 11:20). Part 6.4 is the product spec; Parts 1-5 are gates that apply to every feature.

0. Done: PROGRESS.md, AUDIT.md (rewritten against the new guide), HOSTING.md, one-artifact build plus sw.js and manifest.webmanifest, photo quality check, add-more slots, video frame extraction, upload validation, colour detection, colours JSON and CSV import, recolour preview, report additions (damage index with its arithmetic, rate table, privacy lines, summary image), history search, PWA and offline indicator.
1. Done: colors.json as a real seeded file (169 colours, id, name, family, hex, finish, brand, oem_code, all generic, no invented codes), loaded at runtime and cached by the service worker, with the inlined table as the fallback for a first visit with no network. The export now carries brand and oem_code, and the CSV import accepts brand and oem_code columns.
2. Done, with a limit stated plainly: plate and face blur is a manual tool, because there is no plate or face detector in this build and I will not pretend there is. A switch in the inspection details ("Offer the hide-a-plate-or-face tool on every photo", on by default) turns the tool off for records that do not want it. Open a photo, choose "Hide a plate or face", drag a box, apply: the pixels inside are blurred into the stored photo, so the blur holds in the record, the report, the export and any share, and the report prints how many areas were hidden. Every photo is re-encoded through a canvas when it is taken, which drops the EXIF block and with it any GPS location; measured by importing a JPEG that carried an Exif header and confirming the stored image has none. Automatic blur without a box waits on the models.
3. Done: English / English+Bangla / Bangla switch in the header, remembered per device. Every label in the app was written as English plus a Bangla span, so the switch wraps the bare English text in a span once and CSS shows one language or both; it works for views rendered after the switch too. What it does not reach, stated plainly: the wordmark "Panellog" stays as it is, image alt text and the page title stay English, the hidden screen-reader labels stay English, and a large part of the app is still English in Bangla mode. Measured on 15 Dec from the live screenshots: the report body, the recolour sheet, the blur sheet, the search chrome ("Inspections on this device", "Import", "Export all"), the photo step headings and the "3 of 11" counter all stay English. The switch translates what has been given a Bangla twin and falls back to English where there is none, so no block is left blank; translating the rest is work still to do. The home hero is now translated too: kicker, heading, the intro paragraph, all four numbered lines, the three small claims and the search placeholder. The fallback rule stays as a safety net and should almost never fire now.
3b. Phone fixes from the cross-device audit: the step strip shows a fade on its right edge so it is obvious there is more (it is 518px inside a 390px strip), and every header control is at least 44px tall at every width (measured 44px at 390, 768 and 1280; Import and Export are hidden below 600px).
3a. In progress: the report now has a part-by-part table (one row per part, worst first, findings counted, estimates added) and the print action already saves a PDF through the browser. The recording line is wired to a MODEL_LOADED flag that is false because no weights exist, so the report prints the manual wording today and would print "AI-assisted estimate, not a certified inspection" only when inference actually runs. Still to do here: a real English/Bangla language switch, which needs every inline bilingual label moved behind one dictionary.
4. Model groundwork, buildable with no weights: train.md and training/export scripts, onnxruntime-web loading and caching through the service worker, a clear "no model loaded" state, and a test harness that will report precision, recall and damage-area error once weights exist.
5. Models, blocked: part segmentation, damage detection with confidence and area per part, and the body mask for the recolour preview. Needs ONNX weights, a public dataset licence decision (CarDD or a Roboflow car-damage set), a machine with a GPU to train on, and a small labelled set of real photos for honest precision and recall. Details in AUDIT.md section 4.
6. Quality gates independent of models: Lighthouse numbers, Playwright device matrix, SECURITY.md, 200% zoom and screen-reader passes, real Firefox, Edge and Samsung Internet runs.
7. FINAL_REPORT.md at the end, per Part 7: what is built, what passed, what failed, what needs the owner's decision.

## 6. Model groundwork and the A to Z guide (15 Dec, 12:00)

Model groundwork, files in the repo, nothing trained: `train.md` sets out the datasets and their licences, the free Colab T4 route, the export step and the evaluation step, and what the numbers will and will not prove. `train/prepare_dataset.py`, `train/train_yolo_seg.py`, `train/export_onnx.py` and `train/evaluate_onnx.py`, with `train/classes-damage.yaml` and `train/classes-parts.yaml`, are written and pass `python3 -m py_compile`; none of them has been run, because this machine has no GPU, no dataset and no ultralytics. Datasets settled without spending anything: Roboflow "Car Damages Segmentation" by AI Proyect (CC BY 4.0, 1.8k images, 11 classes) and "car-parts-segmentation" by haty (CC BY 4.0, 2.8k images, 21 classes). CarDD is rejected because its licence needs the lab's consent for commercial use. The test set will be a named public split, and the precision and recall will be reported against it by name. `MODEL_LOADED` stays false, so the report keeps printing the manual wording.

A to Z guide, Bangla: `/downloads/Panellog-guide-Bangla-2026-12-15.pdf`, A5, 16 pages, built from `/downloads/doc/panellog-guide-bn.html` and rendered with headless Chrome. It covers what the tool is and who it is for, the five steps, every screen, what is included, what is deliberately left out and why, the limits, where the data lives, the running cost, and it ends with the next thing to build and what it needs. 17 figures, every one a fresh capture from the live site on 15 Dec between 11:50 and 11:52 at 390px in Bangla mode (script: `capture-doc.mjs`), no mockups. Three figures were recaptured because the first pass did not show what the caption said: the photo grid (now "3 of 11" with three ticks), the search result (now "2 of 2 match"), and the details form (Bangla field labels, with the stray tooltip and the "Finding added" toasts removed). Checks: 16 pages rendered (target was 10 to 16), each section measured at the real 126mm print width so nothing spills, no broken images, and every page read back as an image to confirm each figure matches its caption and no Bangla text is clipped. The guide states plainly that the translation is partial: the report body, the recolour and blur dialogs and some small labels are still English.

## 7. QA programme round two, live (15 Dec, 12:09 to 12:33)

Everything below is on https://panellog.onrender.com/, each item verified on the live page after its commit, not only locally.

1. Saved / not saved marker. A quiet "Saved HH:MM" under the step strip, driven by the result of the actual write, and a loud "Not saved — will retry / Retry now" when the write throws or falls back to memory. Retry re-attempts the primary storage through a new `store.reset()`, because once the store had fallen back to memory a plain retry could never succeed. Proved by forcing IndexedDB and localStorage to throw.
2. Flush on hide. The 250 ms save debounce lost the last keystroke when the page ended inside that window. The debounce is now 120 ms and the pending write is flushed on pagehide, beforeunload and visibilitychange hidden. Proved: type then reload immediately, the plate returns; type then kill the tab, reopen, the record is there.
3. Phone landscape. At 844x390 the step strip sat over the content. The strip is static in that media query, so it reserves its own space. Measured: header bottom 131, strip top 131, gap 0, document width 844. Desktop 1440x900 unchanged.
4. Empty state. A first visit now shows a card above the hero: "No inspections yet / এখনো কোনো পরিদর্শন নেই" with the New inspection action, at y=212 on a 390x844 screen.
5. Heading pairs. English and Bangla inside a heading, strong or label now sit on separate lines with 4px spacing, and the Bangla is hidden in EN-only mode. This is the rule, not one card.
6. Currency and units follow the car's region. A Country / region select (MY, BD, SG, TH, ID, US, GB, DE, EU, Other) sets currency, units and the state list together. EUR and GBP were missing entirely, which meant a European inspection printed "Total estimate (MYR)". Now a US inspection prints "Odometer 41,200 mi", "25 in" and "Total estimate (USD) $ 500.00" in the report and the saved PDF. Units record what the inspector typed; nothing is converted silently.
7. Ten damage types: scratch, dent, crack, rust, missing, paint damage, repaint suspected, panel gap, glass chip, tyre wear.
8. Photo attach hardening. A chosen file went to a single pending callback; if that was cleared between opening the picker and the file arriving, the handler returned with no message. The slot that asked is now remembered, so the file lands in that slot anyway; with neither callback nor slot the app says "That photo was not attached. Tap the photo slot and choose it again."; and after a write the app checks the shot reached the record. Verified live: gallery PNG plus camera JPEG gives "2 of 11", both shots in IndexedDB, 2 images in the report grid, and both photographs present as images in the saved A4 PDF (pdfimages, 3 pages, 561 KB).
9. Body-type panels. A Body type select (sedan, hatchback, SUV, pickup, van, coupe) and a panel list that follows it: a pickup gets Pickup bed and Tailgate and loses the boot lid, a van gets sliding doors and a rear door and loses the boot lid, and the diagram draws those parts (ribbed bed plus tailgate strip on a pickup, long roof plus sliding doors plus rear door on a van). The report prints the body type. Verified by screenshot for sedan, pickup and van and by reading the drawn parts out of the DOM. Limits stated plainly: the sliding doors are thin strips, the coupe has no distinct drawing, and sedan, hatchback, SUV and coupe share one outline.

Still open from the QA list: the panel list per body type (pickup bed and tailgate, van sliding door, pillars, underbody), multiple photos per finding, and the five sample report PDFs. A full QA checkpoint with the defect table and what could not be tested is in /downloads/qa/QA-CHECKPOINT.md.


Hosting: today $0.00 per month (Render static site, always free and no idle spin-down; GitHub free; no database; AI runs on the device). A server plus database for sync, backup and share links would be $13.00 per month on Render, or from $5.00 on Cloudflare Workers. Nothing has been switched or paid for; the figures and the decision are in HOSTING.md.

## Open work as of 15 Dec 2026, 12:43 (+08)

Two changes are in the local build (`app.js` + `/downloads/index.html`, rebuilt 208,907 chars) and are NOT committed:

1. **Index arithmetic sentence (done, tested, in the five PDFs).** `scoreSentence(sc)` in `app.js` replaced the old inline sentence. It now prints "Total subtracted 49.9. 100 − 49.9 = 50.1, rounded to 50." and, when the penalty passes 100, "Total subtracted 222.6, which is more than 100, so the index stops at 0." Previously it printed a false equation (100 − 49.9 = 50).

2. **Map position for findings added from the panel dropdown (not started).** `draftDefaults()` still returns `x: 0.5, y: 0.5`, so every finding added without tapping the diagram stacks at the centre of the car, and the report shows pins that do not sit on the panel they name (visible in all five sample PDFs). Plan: `draftDefaults` returns `x: null, y: null`; a finding keeps the tapped position when the inspector tapped the diagram; at render time a fixup pass places every unpinned finding at the centre of its panel by reading `getBBox()` of `#dg [data-part="<id>"]` inside the diagram's viewBox, then converting to a percentage, and offsets duplicates on the same panel in a small ring. Run the pass in the editor (`damageView`) and in the report (`reportHtml`), before print.

After both: rebuild, regenerate the five samples with `node qa/samples.mjs`, check page 2 of each, then commit `index.html` + `PROGRESS.md` through the GitHub file editor (config-h saving browser; the lease is often held by another task, so retry with backoff).

## Settled 15 Dec 2026, 14:25 (+08)

All three of the following are committed to `index.html` in one change ("Place pins on the panel, say when a finding has no photo, and describe the score cap correctly"):

1. **Score sentence.** The real formula is `1 + Math.min(1.5, Math.log10(1 + area) / 2)`: the cap of 1.5 sits on the half-term, so the multiplier tops out at 2.5 and the cap starts to bite at 999 cm². The old sentence said the cap applied to the log itself, which would have given 1.75 and a different number. The sentence now describes the code, and `scoreSentence()` prints the rounding when the index is not a whole number.
2. **Map pins.** `draftDefaults()` returns `x: null, y: null`; a finding saved without a tapped position takes the centre of the panel it names (`partCentre()` reads `getBBox()` of `#dg [data-part]` against the diagram viewBox), with a small offset for several findings on one panel. The report line reads "pin placed on that panel; the inspector did not tap the diagram" for those, and keeps the percentage for a tapped one. Tapped positions still win.
3. **Pajero wording.** "No photo attached" is now "Recorded without a photograph", with one line above the section saying a photograph is optional per finding and that the photo record above is the full set taken.
