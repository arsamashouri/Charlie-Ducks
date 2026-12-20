
import os
import json

EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp", ".gif")

def get_files(folder):
    return sorted(
        file
        for file in os.listdir(folder)
        if file.lower().endswith(EXTENSIONS)
        and os.path.isfile(os.path.join(folder, file))
    )

data = {
    "images": get_files("ducks-images"),
    "gifs": get_files("ducks-gifs")
}

with open("ducks.json", "w") as f:
    json.dump(data, f, indent=2)

print("Images:", len(data["images"]))
print("GIFs:", len(data["gifs"]))
print("Manifest generated.")
