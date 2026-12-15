# train.md — how the Panellog models are trained, exported and measured

This file is the honest plan and the exact commands. Read the first section before anything else: **no model is trained, exported or shipped yet**, and the app does not pretend otherwise. The report says findings were recorded by hand because they were.

## 1. Datasets chosen, and why (decided 15 Dec, no owner decision needed)

I read the licences myself rather than asking the owner. The rule was simple: only a dataset whose licence allows him to ship a commercial product can be used.

| Dataset | Licence, read on 15 Dec | Verdict |
| --- | --- | --- |
| CarDD (PIC Lab, CAS) | "The CarDD dataset can be used for statistical and scientific research purposes... the user must first obtain prior consent from the PIC Lab... Any commercial use of the dataset should be authorized by the PIC Lab first." (cardd-ustc.github.io/docs/CarDD_license.pdf) | **Rejected.** Needs their written consent for commercial use, and it is not ours to assume. Not used, not trained on, not shipped. |
| Roboflow "Car Damages Segmentation" by AI Proyect | CC BY 4.0 (universe.roboflow.com/ai-proyect/car-damages-segmentation) | **Chosen for damage.** 1.8k images, instance segmentation, 11 classes: Scratch, Dent, Broken part, broken_lamp, broken_mirror, Cracked, cracked_glass, dent_hail, Missing part, Paint damage, tire_flat. |
| Roboflow "car-parts-segmentation" by haty | CC BY 4.0 (universe.roboflow.com/haty/car-parts-segmentation-0gniu-xqwpc) | **Chosen for parts.** 2.8k images, instance segmentation, 21 classes including hood, trunk, roof, fender, front bumper, front door, front wheel, grille, license plate, quarter panel. |

CC BY 4.0 allows commercial use with attribution. The attribution line that must ship with any weights trained on them is written down in section 5, and it has to appear in the app's credits and the report footer before a model goes live.

Class mapping: the datasets' class names are mapped to the app's own lists in `train/classes-damage.yaml` and `train/classes-parts.yaml`. Where a dataset class has no equivalent (tire_flat, misalignment, crush), it is dropped rather than guessed into a neighbouring class, and the dropped names are listed in the mapping file so the gap is visible.

## 1a. Compute: free only

The owner cannot pay, so no GPU is rented and no plan is bought. The route is a free Google Colab notebook (free tier gives a T4 GPU for a limited number of hours a week), which is enough for a small YOLO segmentation model at 640px on 1.8k-2.8k images at a low epoch count. The exact steps are in `train/README.md`.

What this environment cannot do, stated plainly: this build sandbox has no GPU, no dataset download and no ultralytics install, so **no model has been trained here and no precision or recall number exists yet.** The scripts, class lists and evaluation harness are written and syntax-checked; they have not been run. Anything that quotes a number from them today would be quoting a fixture, and the harness is built to print `fixture` in that case.

## 2. Task definition

- **Damage model:** instance segmentation, classes `scratch, dent, crack, broken_part, shattered_glass, broken_light, missing_part, paint_chip, rust, deformation`. Output: mask, box, class, confidence.
- **Parts model:** instance segmentation over the car body: `bumper_front, bumper_rear, bonnet, boot, door_front_left, door_front_right, door_rear_left, door_rear_right, fender_front_left, fender_front_right, fender_rear_left, fender_rear_right, roof, windscreen, window_side, headlight_left, headlight_right, taillight_left, taillight_right, mirror_left, mirror_right, wheel_fl, wheel_fr, wheel_rl, wheel_rr, grille, plate`.
- **Body mask model:** binary body/non-body segmentation, used by the recolour preview so glass, tyres and chrome are not repainted. This can be derived from the parts model by unioning body panels, so it may not need separate training.

Damage area as a percentage of a part = `area(damage mask ∩ part mask) / area(part mask)`. That is why both models are needed for the spec's per-part percentage.

## 3. Training

```bash
# 1. environment
python -m venv .venv && . .venv/bin/activate
pip install ultralytics onnx onnxruntime pillow numpy pyyaml

# 2. data (download yourself, then convert to YOLO segmentation layout)
python train/prepare_dataset.py --src /data/cardd --out /data/yolo-damage --classes train/classes-damage.yaml
python train/prepare_dataset.py --src /data/parts --out /data/yolo-parts --classes train/classes-parts.yaml

# 3. train
python train/train_yolo_seg.py --data /data/yolo-damage/data.yaml --model yolov8n-seg.pt --epochs 120 --imgsz 640 --out runs/damage
python train/train_yolo_seg.py --data /data/yolo-parts/data.yaml  --model yolov8n-seg.pt --epochs 120 --imgsz 640 --out runs/parts

# 4. export to ONNX and quantise for phones
python train/export_onnx.py --weights runs/damage/weights/best.pt --out models/damage.onnx --imgsz 640 --int8
python train/export_onnx.py --weights runs/parts/weights/best.pt  --out models/parts.onnx  --imgsz 640 --int8

# 5. measure honestly on the held-out real photos
python train/evaluate_onnx.py --model models/damage.onnx --data /data/test-real --out reports/damage-eval.json
```

The scripts are in `train/`. They are written to run on a machine with a GPU and a dataset; they have not been run here, because this environment has neither. Say so in any report that quotes them.

## 4. Where the weights go

`models/damage.onnx` and `models/parts.onnx` are served beside `index.html` and cached by the service worker, the same way `colors.json` is. `index.html` sets `MODEL_LOADED = false` today. It flips to true only when a model file loads and returns real detections; until then the report keeps the manual wording and the UI says no model is loaded.

Quantisation: int8 with a calibration set of about 200 real photos. Check the size: two int8 segmentation models at 640px are typically 3–12 MB each. That is fine for a PWA cache and hopeless for inlining in one HTML file, which is why the models ship as files.

## 5. What gets reported, and how

`train/evaluate_onnx.py` writes a JSON and prints a table with, per class:

- **Precision and recall** at IoU 0.5, plus mAP50-95.
- **Damage-area error:** mean absolute error of `area(damage ∩ part) / area(part)` against the hand-marked truth in the same split, in percentage points.
- **Colour accuracy:** the share of photos where the detected colour family matches the hand-checked family, and the mean ΔE to the measured body colour.

Every number is reported with its provenance: the dataset name, the Roboflow version, and the split it was measured on (the dataset's own `test` split, generated by Roboflow and named in the report). A number without that provenance does not go in PROGRESS.md, AUDIT.md or FINAL_REPORT.md.

What those numbers do and do not prove: they measure performance on photos from the same datasets, which are stock and workshop pictures, not Malaysian cars photographed on a phone in a workshop yard. A good test-split number does not prove it works on his customers' cars; a weak number proves it does not work well even on the easy set. Both are stated as they are.

Attribution line required by CC BY 4.0, to ship with any weights:

> Damage model trained on the Roboflow Universe dataset "Car Damages Segmentation" by AI Proyect (CC BY 4.0). Parts model trained on "car-parts-segmentation" by haty (CC BY 4.0). Modified: converted to ONNX and quantised for on-device inference.

## 6. Honesty rules for this work

- No model weights in the repository until the attribution line is in the app and the report.
- No invented precision or recall. Every number comes from `evaluate_onnx.py` on a named split.
- No mock detector in the app. If weights are missing, the app stays manual and says so.
- Training data is never committed; only scripts, class lists and the attribution.
- If free compute cannot produce a model worth shipping, that is the answer: it goes in FINAL_REPORT.md as a limit, not as a request for money.
