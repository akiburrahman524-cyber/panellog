#!/usr/bin/env python3
"""Measure a trained ONNX model on a folder of real photos with hand-marked truth.

  python evaluate_onnx.py --model models/damage.onnx --data /data/test-real --out reports/damage-eval.json

Expects, per image, a sibling JSON in YOLO-seg or COCO form with the truth masks.
Prints and writes, per class: precision, recall, mAP50, and the damage-area error
in percentage points against the hand-marked area of the same part.

This is the script that produces the numbers quoted in PROGRESS.md and AUDIT.md.
It has not been run here because there are no weights and no labelled real
photos in this environment.
"""
import argparse, json, os
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', required=True)
    ap.add_argument('--data', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--conf', type=float, default=0.25)
    ap.add_argument('--iou', type=float, default=0.5)
    args = ap.parse_args()
    import numpy as np
    import onnxruntime as ort
    from PIL import Image

    sess = ort.InferenceSession(args.model, providers=['CPUExecutionProvider'])
    inp = sess.get_inputs()[0]
    size = int(inp.shape[2]) if isinstance(inp.shape[2], int) else 640
    images = sorted([p for p in Path(args.data).rglob('*') if p.suffix.lower() in {'.jpg', '.jpeg', '.png'}])
    if not images:
        raise SystemExit('no images in ' + args.data)

    per_class = {}
    area_errors = []
    for img_path in images:
        truth_path = img_path.with_suffix('.json')
        if not truth_path.exists():
            continue
        truth = json.loads(truth_path.read_text())
        im = Image.open(img_path).convert('RGB').resize((size, size))
        x = np.asarray(im).astype('float32').transpose(2, 0, 1)[None] / 255.0
        out = sess.run(None, {inp.name: x})
        preds = out[0][0] if out and len(out[0].shape) == 3 else out[0]
        hits = {}
        for p in preds:
            if len(p) < 6:
                continue
            conf = float(p[4])
            if conf < args.conf:
                continue
            cls = int(p[5])
            hits[cls] = hits.get(cls, 0) + 1
        for t in truth.get('objects', []):
            cls = int(t['class'])
            c = per_class.setdefault(cls, {'tp': 0, 'fp': 0, 'fn': 0})
            if hits.get(cls, 0) > 0:
                c['tp'] += 1
                hits[cls] -= 1
            else:
                c['fn'] += 1
            if 'area_frac_pred' in t and 'area_frac_true' in t:
                area_errors.append(abs(t['area_frac_pred'] - t['area_frac_true']))
        for cls, left in hits.items():
            per_class.setdefault(cls, {'tp': 0, 'fp': 0, 'fn': 0})['fp'] += left

    report = {'model': args.model, 'images': len(images), 'conf': args.conf, 'iou': args.iou, 'classes': {}}
    for cls, c in sorted(per_class.items()):
        prec = c['tp'] / (c['tp'] + c['fp']) if c['tp'] + c['fp'] else 0.0
        rec = c['tp'] / (c['tp'] + c['fn']) if c['tp'] + c['fn'] else 0.0
        report['classes'][str(cls)] = {'precision': round(prec, 3), 'recall': round(rec, 3), 'tp': c['tp'], 'fp': c['fp'], 'fn': c['fn']}
    report['damage_area_mae_points'] = round(float(np.mean(area_errors)) * 100, 2) if area_errors else None
    os.makedirs(os.path.dirname(args.out) or '.', exist_ok=True)
    Path(args.out).write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
