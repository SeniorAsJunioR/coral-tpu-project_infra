#!/usr/bin/env python3
from pycoral.utils.edgetpu import make_interpreter
from pycoral.adapters import common, classify
from PIL import Image
import time

MODEL = 'models/mobilenet_v2_1.0_224_inat_bird_quant_edgetpu.tflite'
IMAGE = 'test_images/loro_verde.jpg'
TOP_K = 3

def load_image(path):
    img = Image.open(path).convert('RGB').resize((224,224))
    return img

def main():
    interpreter = make_interpreter(MODEL)
    interpreter.allocate_tensors()

    img = load_image(IMAGE)
    common.set_input(interpreter, img)    # ? Usar common.set_input

    start = time.time()
    interpreter.invoke()
    inference_time = (time.time() - start) * 1000  # ms

    results = classify.get_classes(interpreter, top_k=TOP_K)
    print(f"Inference time: {inference_time:.2f} ms")
    print("Top results:")
    for cls in results:
        print(f"  Class ID: {cls.id}, Score: {cls.score:.4f}")

if __name__ == '__main__':
    main()
