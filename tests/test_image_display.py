
import cv2
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
sample_folder = project_folder / "data" / "sample_labels"

image_files = sorted(
    p for p in sample_folder.iterdir()
    if p.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
)

print("IMAGE DIMENSION REPORT", flush=True)
print("-" * 40, flush=True)

successful = 0
failed = 0

for image_path in image_files:
    image = cv2.imread(str(image_path))

    if image is not None:
        height, width, channels = image.shape
        print(
            f"{image_path.name}: "
            f"Width={width}, Height={height}, "
            f"Channels={channels}",
            flush=True
        )
        successful += 1
    else:
        print(f"{image_path.name}: Could not load", flush=True)
        failed += 1

print("-" * 40)
print("TOTAL IMAGES:", len(image_files))
print("SUCCESSFULLY INSPECTED:", successful)
print("FAILED:", failed)
