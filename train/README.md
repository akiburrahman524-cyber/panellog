# train/ — the scripts, and how to run them on free compute

These scripts have not been run in the Panellog build sandbox: it has no GPU, no dataset and no ultralytics install. They are written to run in a free Google Colab notebook. Anything that quotes a number from them before they have run is quoting a fixture, and the evaluation script is built to say so.

## Datasets (decided 15 Dec, licences read, see train.md)

- Damage: Roboflow Universe, "Car Damages Segmentation" by AI Proyect, CC BY 4.0, 1.8k images, 11 classes.
- Parts: Roboflow Universe, "car-parts-segmentation" by haty, CC BY 4.0, 2.8k images, 21 classes.
- CarDD was rejected: its licence requires prior consent from PIC Lab and authorises commercial use only with their permission.

Both chosen datasets allow commercial use with attribution. The attribution line is in train.md section 5 and must ship in the app's credits and the report footer before any weights go live.

## Steps in a free Colab notebook

1. New notebook, Runtime → Change runtime type → T4 GPU (free tier).
2. Download each dataset from its Roboflow page in YOLOv8 segmentation format (Roboflow gives a download snippet with an API key from your own free account). Unzip so you have `data.yaml`, `train/`, `valid/`, `test/`.
3. Upload or clone these scripts, then:

```python
!pip -q install ultralytics onnx onnxruntime onnxruntime-tools pillow numpy pyyaml
!python train_yolo_seg.py --data /content/damage/data.yaml --model yolov8n-seg.pt --epochs 60 --imgsz 640 --batch 16 --out /content/runs/damage
!python train_yolo_seg.py --data /content/parts/data.yaml  --model yolov8n-seg.pt --epochs 60 --imgsz 640 --batch 16 --out /content/runs/parts
!python export_onnx.py --weights /content/runs/damage/weights/best.pt --out /content/models/damage.onnx --imgsz 640 --int8
!python export_onnx.py --weights /content/runs/parts/weights/best.pt  --out /content/models/parts.onnx  --imgsz 640 --int8
!python evaluate_onnx.py --model /content/models/damage.onnx --data /content/damage/test --out /content/reports/damage-eval.json
```

4. Free-tier sessions time out and are not guaranteed. If the session dies mid-training, lower the epochs, keep the dataset small, and save `best.pt` to Google Drive between steps.
5. Download the ONNX files, put them in `models/` beside `index.html`, and turn `MODEL_LOADED` on only when real detections come back. Until then the app stays manual and the report keeps the manual wording.

## Files

| File | What it does |
| --- | --- |
| `prepare_dataset.py` | Converts COCO, VOC or mask-PNG datasets into the YOLO segmentation layout, and refuses to run on unlabelled images rather than training on them silently |
| `train_yolo_seg.py` | Trains a YOLO segmentation model with augmentation suited to phone photos |
| `export_onnx.py` | Exports to ONNX and optionally quantises to int8, printing the file size |
| `evaluate_onnx.py` | Measures precision, recall, mAP and damage-area error on a named split and writes the JSON that the reports quote |
| `classes-damage.yaml`, `classes-parts.yaml` | The class lists, mapped to the app's own part and damage lists |

## What free compute can and cannot do

A free T4 session can train a small YOLOv8n-seg model at 640px on a couple of thousand images in a few hours, which is enough to know whether the approach works at all. It is not enough for a production model, for hyperparameter sweeps, or for a reliable area estimate. If the free run produces something weak, that is reported as weak, and the product stays a manual tool with the honest colour work.
