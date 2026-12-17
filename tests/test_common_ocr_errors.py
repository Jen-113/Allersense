
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import convert_to_grayscale

image_folder = project_root / "data" / "sample_labels"

difficult_labels = [
    "label13",
    "label15",
    "label16",
    "label17"
]

print("=" * 80)
print("ALLERSENSE - COMMON OCR ERROR ANALYSIS")
print("=" * 80)

for label in difficult_labels:

    image_path = None

    for extension in [".jpg", ".jpeg", ".png"]:
        candidate = image_folder / f"{label}{extension}"

        if candidate.exists():
            image_path = candidate
            break

    if image_path is None:
        print(f"\n{label}: Image not found!")
        continue

    image = cv2.imread(str(image_path))

    if image is None:
        print(f"\nCould not load {image_path.name}")
        continue

    gray = convert_to_grayscale(image)

    extracted_text = extract_text(gray, psm=6)

    print("\n" + "=" * 80)
    print(f"OCR OUTPUT: {image_path.name}")
    print("=" * 80)

    print(extracted_text)

print("\n" + "=" * 80)
print("COMMON OCR ERROR ANALYSIS COMPLETED!")
print("=" * 80)
