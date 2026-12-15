#!/usr/bin/env python3
"""Train a YOLO segmentation model. Run on a machine with a GPU and a dataset.

  python train_yolo_seg.py --data /data/yolo-damage/data.yaml --model yolov8n-seg.pt --epochs 120 --imgsz 640 --out runs/damage

Not run in the Panellog build environment: no GPU, no dataset, no ultralytics.
"""
import argparse

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', required=True)
    ap.add_argument('--model', default='yolov8n-seg.pt')
    ap.add_argument('--epochs', type=int, default=120)
    ap.add_argument('--imgsz', type=int, default=640)
    ap.add_argument('--batch', type=int, default=16)
    ap.add_argument('--out', default='runs/seg')
    args = ap.parse_args()
    from ultralytics import YOLO
    model = YOLO(args.model)
    model.train(data=args.data, epochs=args.epochs, imgsz=args.imgsz, batch=args.batch,
                project=args.out, name='train', exist_ok=True,
                hsv_h=0.015, hsv_s=0.6, hsv_v=0.45, degrees=8, translate=0.08, scale=0.4,
                fliplr=0.5, mosaic=0.6, close_mosaic=12)
    m = model.val()
    print('mAP50 mask', float(m.seg.map50), 'mAP50-95 mask', float(m.seg.map))

if __name__ == '__main__':
    main()
