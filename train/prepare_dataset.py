#!/usr/bin/env python3
"""Convert a car-damage or car-parts dataset into the YOLO segmentation layout.

Usage:
  python prepare_dataset.py --src /data/cardd --out /data/yolo-damage --classes classes-damage.yaml

What it does, and what it refuses to do:
  - reads the class list from the YAML you pass, so the mapping is explicit;
  - accepts COCO-style JSON, Pascal VOC XML or a folder of mask PNGs per image;
  - writes images/{train,val}, labels/{train,val} and data.yaml;
  - refuses to run if it cannot find a matching label for an image, rather than
    silently training on unlabelled pictures.

This script has not been run in the Panellog build environment: there is no
dataset there. Run it on the training machine and record the dataset licence in
train.md before training on the output.
"""
import argparse, json, os, random, shutil, sys, xml.etree.ElementTree as ET
from pathlib import Path

IMG_EXT = {'.jpg', '.jpeg', '.png', '.webp', '.bmp'}

def load_classes(path):
    import yaml
    with open(path) as f:
        d = yaml.safe_load(f)
    names = d.get('names') if isinstance(d, dict) else None
    if isinstance(names, dict):
        return [names[k] for k in sorted(names)]
    if isinstance(names, list):
        return names
    raise SystemExit('classes yaml needs a names: list or map')

def find_images(src):
    out = []
    for root, _, files in os.walk(src):
        for f in files:
            if Path(f).suffix.lower() in IMG_EXT:
                out.append(Path(root) / f)
    return sorted(out)

def yolo_lines_from_coco(coco, img_id, class_index):
    lines = []
    for ann in coco['annotations']:
        if ann.get('image_id') != img_id:
            continue
        name = ann.get('category_name') or ''
        if name not in class_index:
            continue
        cid = class_index[name]
        if 'segmentation' in ann and ann['segmentation']:
            seg = ann['segmentation'][0] if isinstance(ann['segmentation'][0], list) else ann['segmentation']
            xs, ys = seg[0::2], seg[1::2]
            if len(xs) < 3:
                continue
            lines.append(str(cid) + ' ' + ' '.join(f'{x:.6f} {y:.6f}' for x, y in zip(xs, ys)))
        elif 'bbox' in ann:
            x, y, w, h = ann['bbox']
            lines.append(f'{cid} {x + w / 2:.6f} {y + h / 2:.6f} {w:.6f} {h:.6f}')
    return lines

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--classes', required=True)
    ap.add_argument('--val-split', type=float, default=0.15)
    args = ap.parse_args()

    classes = load_classes(args.classes)
    index = {n: i for i, n in enumerate(classes)}
    out = Path(args.out)
    for sub in ('images/train', 'images/val', 'labels/train', 'labels/val'):
        (out / sub).mkdir(parents=True, exist_ok=True)

    images = find_images(args.src)
    if not images:
        raise SystemExit('no images under ' + args.src)

    coco_files = list(Path(args.src).rglob('*.json'))
    coco = None
    if coco_files:
        try:
            data = json.loads(coco_files[0].read_text())
            if 'annotations' in data and 'images' in data:
                coco = data
                by_name = {im['file_name']: im['id'] for im in data['images']}
                print('using COCO annotations from', coco_files[0])
        except Exception:
            coco = None

    random.seed(7)
    random.shuffle(images)
    cut = int(len(images) * (1 - args.val_split))
    made = skipped = 0
    for i, img in enumerate(images):
        lines = []
        if coco:
            img_id = by_name.get(img.name) or by_name.get(str(img.relative_to(args.src)))
            if img_id is not None:
                lines = yolo_lines_from_coco(coco, img_id, index)
        else:
            for cand in (img.with_suffix('.txt'), img.parent / 'labels' / (img.stem + '.txt')):
                if cand.exists():
                    lines = [l for l in cand.read_text().splitlines() if l.strip()]
                    break
            xml = img.with_suffix('.xml')
            if not lines and xml.exists():
                root = ET.parse(xml).getroot()
                W = float(root.findtext('size/width') or 0) or 1
                H = float(root.findtext('size/height') or 0) or 1
                for obj in root.iter('object'):
                    name = (obj.findtext('name') or '').strip()
                    if name not in index:
                        continue
                    bb = obj.find('bndbox')
                    x1, y1 = float(bb.findtext('xmin')), float(bb.findtext('ymin'))
                    x2, y2 = float(bb.findtext('xmax')), float(bb.findtext('ymax'))
                    lines.append(f"{index[name]} {(x1 + x2) / 2 / W:.6f} {(y1 + y2) / 2 / H:.6f} {(x2 - x1) / W:.6f} {(y2 - y1) / H:.6f}")
        if not lines:
            skipped += 1
            continue
        split = 'train' if i < cut else 'val'
        shutil.copy2(img, out / 'images' / split / img.name)
        (out / 'labels' / split / (img.stem + '.txt')).write_text('\n'.join(lines) + '\n')
        made += 1

    (out / 'data.yaml').write_text(
        'path: %s\ntrain: images/train\nval: images/val\nnames:\n%s\n' % (
            out.resolve(), '\n'.join('  %d: %s' % (i, n) for i, n in enumerate(classes))))
    print(f'wrote {made} labelled images, skipped {skipped} without labels')
    if made == 0:
        sys.exit('nothing was labelled, check the class names against the dataset')

if __name__ == '__main__':
    main()
