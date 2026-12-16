import cv2
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
image_folder = project_root / "data" / "sample_labels"

print("=" * 65)
print("ALLERSENSE - IMAGE DIMENSION ANALYSIS")
print("=" * 65)

print(f"{'IMAGE':<20}{'WIDTH':<12}{'HEIGHT':<12}{'SIZE'}")
print("-" * 65)

total_images = 0

for image_path in sorted(image_folder.glob("*")):

    if image_path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        continue

    image = cv2.imread(str(image_path))

    if image is None:
        print(f"{image_path.name:<20} IMAGE LOAD FAILED")
        continue

    height, width = image.shape[:2]

    total_images += 1

    print(
        f"{image_path.name:<20}"
        f"{width:<12}"
        f"{height:<12}"
        f"{width * height} pixels"
    )

print("-" * 65)
print("Total images analysed:", total_images)
print("=" * 65)