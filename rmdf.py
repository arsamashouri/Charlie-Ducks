
import os
import imagehash
from PIL import Image

PATH_A = "/ducks"
PATH_B = "/ducks-images"

THRESHOLD = 15  # Lower = stricter, higher = more approximate matches

def get_hash(path):
    try:
        with Image.open(path) as img:
            return imagehash.phash(img.convert("RGB"))
    except Exception:
        return None

# Hash images in B
hashes_b = []

for root, _, files in os.walk(PATH_B):
    for name in files:
        h = get_hash(os.path.join(root, name))
        if h is not None:
            hashes_b.append(h)

# Compare and remove duplicates from A
removed = 0

for root, _, files in os.walk(PATH_A):
    for name in files:
        path = os.path.join(root, name)
        h = get_hash(path)

        if h is None:
            continue

        if any(h - other <= THRESHOLD for other in hashes_b):
            os.remove(path)
            removed += 1
            print("Removed:", path)

print(f"\nRemoved {removed} visually similar images.")
