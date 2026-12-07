
import sys
from pathlib import Path

# Locate the project folders
project_folder = Path(__file__).resolve().parent.parent
ocr_folder = project_folder / "ocr"
sample_folder = project_folder / "data" / "sample_labels"

# Import our image loader
sys.path.append(str(ocr_folder))
from image_loader import load_image

# Find all supported image files
image_files = sorted(
    p for p in sample_folder.iterdir()
    if p.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
)

print("Total images found:", len(image_files))
print("\nStarting image loading tests...\n")

successful = 0
failed = 0

for image_path in image_files:
    print("Testing:", image_path.name)

    image = load_image(str(image_path))

    if image is not None:
        successful += 1
    else:
        failed += 1

    print("-" * 40)

print("\nIMAGE LOADING TEST SUMMARY")
print("Total images:", len(image_files))
print("Successfully loaded:", successful)
print("Failed to load:", failed)
