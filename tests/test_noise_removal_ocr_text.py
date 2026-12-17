
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import (
    convert_to_grayscale,
    remove_noise
)

labels = ["label14.jpeg", "label16.jpeg", "label10.jpeg"]

for label in labels:

    image_path = project_root / "data" / "sample_labels" / label
    image = cv2.imread(str(image_path))

    if image is None:
        print(f"Could not load {label}")
        continue

    gray_image = convert_to_grayscale(image)
    denoised_image = remove_noise(gray_image)

    original_text = extract_text(gray_image, psm=6)
    denoised_text = extract_text(denoised_image, psm=6)

    print("\n" + "=" * 65)
    print(f"ORIGINAL OCR TEXT - {label}")
    print("=" * 65)
    print(original_text)

    print("\n" + "=" * 65)
    print(f"DENOISED OCR TEXT - {label}")
    print("=" * 65)
    print(denoised_text)

print("\nTEXT COMPARISON COMPLETED!")
