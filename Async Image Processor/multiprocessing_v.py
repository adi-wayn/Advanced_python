import os
from PIL import Image
from multiprocessing import Pool, cpu_count
from time import time

INPUT_DIR = "images"
OUTPUT_DIR = "output_processes"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def resize_image(filename):
    path = os.path.join(INPUT_DIR, filename)
    img = Image.open(path)
    img = img.resize((300, 300))
    save_path = os.path.join(OUTPUT_DIR, filename)
    img.save(save_path)
    return filename

def run_multiprocess():
    start = time()
    files = os.listdir(INPUT_DIR)

    with Pool(cpu_count()) as p:
        for f in p.imap_unordered(resize_image, files):
            print("Done:", f)

    print("Multiprocessing time:", time() - start)

if __name__ == "__main__":
    run_multiprocess()