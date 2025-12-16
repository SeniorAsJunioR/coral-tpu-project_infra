#!/usr/bin/env python3
from pycoral.utils.edgetpu import make_interpreter
from pycoral.adapters import common, detect
from PIL import Image

MODEL = 'ssd_mobilenet_v2_coco_quant_postprocess_edgetpu.tflite'
IMAGE = 'parrot.jpg'

interpreter = make_interpreter(MODEL)
interpreter.allocate_tensors()

# Redimensionar imagen a 300x300
img = Image.open(IMAGE).convert('RGB').resize((300, 300))

common.set_input(interpreter, img)
interpreter.invoke()

# CORRECCION: get_objects sin threshold, filtrar despues
objs = detect.get_objects(interpreter, score_threshold=0.4)

print('Objects detected:')
if len(objs) == 0:
    print('  No objects detected above threshold')
else:
    for obj in objs:
        print(f'  ID: {obj.id}, Score: {obj.score:.2f}, Box: {obj.bbox}')
