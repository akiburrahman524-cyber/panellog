#!/usr/bin/env python3
"""Export a trained YOLO segmentation model to ONNX and optionally quantise to int8.

  python export_onnx.py --weights runs/damage/weights/best.pt --out models/damage.onnx --imgsz 640 --int8

Not run in the Panellog build environment. Run it after training, then check the
file size and re-run evaluate_onnx.py on the quantised file: int8 can cost a few
points of mAP, and the app should quote the measured number, not the float one.
"""
import argparse, os

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--weights', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--imgsz', type=int, default=640)
    ap.add_argument('--int8', action='store_true')
    ap.add_argument('--calib', default=None, help='folder of ~200 real photos for int8 calibration')
    args = ap.parse_args()
    from ultralytics import YOLO
    model = YOLO(args.weights)
    path = model.export(format='onnx', imgsz=args.imgsz, simplify=True, opset=12)
    os.makedirs(os.path.dirname(args.out) or '.', exist_ok=True)
    os.replace(path, args.out)
    print('exported', args.out, os.path.getsize(args.out), 'bytes')
    if args.int8:
        from onnxruntime.quantization import quantize_dynamic, QuantType
        q = args.out.replace('.onnx', '-int8.onnx')
        quantize_dynamic(args.out, q, weight_type=QuantType.QInt8)
        print('quantised', q, os.path.getsize(q), 'bytes')
        if args.calib:
            print('static int8 calibration from', args.calib, 'is a separate step; dynamic quantisation is what ran here')

if __name__ == '__main__':
    main()
