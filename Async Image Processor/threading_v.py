import os
from PIL import Image
from threading import Thread
from time import time

INPUT_DIR = "images"
OUTPUT_DIR = "output_threads"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def resize_image(filename):
    path = os.path.join(INPUT_DIR, filename)
    img = Image.open(path)
    img = img.resize((300, 300))
    save_path = os.path.join(OUTPUT_DIR, filename)
    img.save(save_path)
    print(f"Done: {filename}")

def run_threaded():
    start = time()
    threads = []

    for filename in os.listdir(INPUT_DIR):
        t = Thread(target=resize_image, args=(filename,))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print("Threading time:", time() - start)

if __name__ == "__main__":
    run_threaded()