# Panellog — Car Damage Inspector

Free, no-signup browser tool for recording car damage by hand: guided photos, panel-by-panel marking, comparison against an earlier inspection, and a printable A4 report. Everything stays in the browser. No account, no server, no AI detection.

Live: https://panellog.onrender.com/
Repo: https://github.com/akiburrahman524-cyber/panellog (public, index.html + README.md)
Owner: Akibur Rahman. Language: English with Bangla labels. Malaysia first (MYR default, Malaysian states, Malaysian plate hint).

Last updated: 15 Dec 2026, 10:01 (+08).

---

## 1. What exists today (verified on disk, not from memory)

| Path | What it is | Size |
| --- | --- | --- |
| `/downloads/build/shell.html` | HTML shell: head, header, step nav, view container, theme bootstrap script | 60 lines |
| `/downloads/build/app.css` | All styles: tokens, light + dark themes, print sheet, responsive rules | 496 lines |
| `/downloads/build/app.js` | Whole app: storage, routing, views, comparison, report, export/import, theme | 1,103 lines |
| `/downloads/build/build.mjs` | Inlines CSS and JS into one HTML file | 9 lines |
| `/downloads/index.html` | Built artifact, single file, 182,107 bytes | 182,107 B |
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
| `/downloads/build/AUDIT.md` | Audit of the draft against the new car-inspection spec, with the model blocker | — |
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

## 5. Next tasks, in order (set by the car-inspection spec of 15 Dec)

0. Done: PROGRESS.md, AUDIT.md, CSV export, one artifact, scratch scripts removed, photo quality check, add-more slots.
1. Done: video upload with best-frame extraction (sharpness and brightness scoring, near-duplicate rejection), and hardening of upload validation (type, size, image-only data URLs on import).
2. Done: colour detection (HEX, RGB, closest match against a 169-colour table, manual override), colors.json export and import, and CSV import of paint codes. No OEM codes are invented; entries that are not verified stay marked generic.
3. Done: recolour preview (colour-similarity body mask, four finishes, before/after slider, PNG download).
4. Done: report work, colour block, damage score, editable price table by part and damage type with currency, privacy lines, share image.
5. Done: history search across plate, make, model, variant, year, customer, job ref, inspector, workshop, location, notes, both dates, currency and every finding's panel, damage type and severity, in English and Bangla. Every word typed must match, the header says how many of how many matched, and no match shows a plain message with an empty state. Comparing from history already worked: open a record, Compare, pick the earlier inspection.
6. Done: PWA. manifest.webmanifest (standalone, theme colours, SVG icon embedded as a data URL so no binary file needed committing) and sw.js (network first, cache only as a fallback, so a new build is picked up whenever the phone is online). The footer shows Online or "Offline - everything still works on this device" and switches live. This deliberately breaks the single-artifact rule: a service worker and a manifest must be separate files beside index.html, and the repo now holds index.html, sw.js and manifest.webmanifest. Render serves sw.js as application/javascript and the manifest with a generic content type because it does not know .webmanifest; Chrome parses it and the tests prove registration and offline reload work.
7. Next: plate and face blur.
8. Model work, blocked: needs ONNX weights for car-damage and car-parts models, a dataset licence decision, and a runtime decision for onnxruntime-web assets. This environment has no ML stack, no GPU and no labelled test set, so precision, recall and damage-area error cannot be reported honestly yet. Details in AUDIT.md section 4.
9. SECURITY.md, Playwright device matrix, Lighthouse numbers.
