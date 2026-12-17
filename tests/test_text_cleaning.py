
import sys
from pathlib import Path
import cv2

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import convert_to_grayscale
from ocr.text_cleaner import clean_ocr_text

image_folder = project_root / "data" / "sample_labels"

test_labels = [
    "label13",
    "label15",
    "label16",
    "label17"
]

print("=" * 70)
print("ALLERSENSE - OCR TEXT CLEANING COMPARISON")
print("=" * 70)

for label in test_labels:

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

    cleaned_text = clean_ocr_text(extracted_text)

    print("\n" + "=" * 70)
    print(f"LABEL: {image_path.name}")
    print("=" * 70)

    print("\n--- ORIGINAL OCR TEXT ---")
    print(repr(extracted_text))

    print("\n--- CLEANED OCR TEXT ---")
    print(repr(cleaned_text))

print("\n" + "=" * 70)
print("OCR TEXT CLEANING COMPARISON COMPLETED!")
print("=" * 70)
