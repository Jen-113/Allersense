
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import (
    convert_to_grayscale,
    resize_image,
    remove_noise
)

labels = [
    "label03.jpeg",
    "label10.jpeg",
    "label14.jpeg",
    "label16.jpeg"
]

for label in labels:

    image_path = project_root / "data" / "sample_labels" / label
    image = cv2.imread(str(image_path))

    if image is None:
        print(f"Could not load {label}")
        continue

    gray = convert_to_grayscale(image)

    denoised = remove_noise(gray)

    resized_denoised = remove_noise(
        resize_image(gray)
    )

    original_text = extract_text(gray, psm=6)
    denoised_text = extract_text(denoised, psm=6)
    combined_text = extract_text(resized_denoised, psm=6)

    print("\n" + "=" * 70)
    print(f"LABEL: {label}")
    print("=" * 70)

    print("\nORIGINAL GRAYSCALE OCR")
    print("-" * 70)
    print(original_text)

    print("\nNOISE REMOVAL OCR")
    print("-" * 70)
    print(denoised_text)

    print("\nRESIZING + NOISE REMOVAL OCR")
    print("-" * 70)
    print(combined_text)

print("\nPREPROCESSING TEXT COMPARISON COMPLETED!")
