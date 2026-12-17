
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import (
    convert_to_grayscale,
    resize_image,
    remove_noise,
    enhance_contrast
)
from ocr.image_quality import calculate_ocr_confidence

image_folder = project_root / "data" / "sample_labels"

difficult_labels = [
    "label13",
    "label15",
    "label16",
    "label17"
]

print("=" * 80)
print("ALLERSENSE - DIFFICULT LABEL PREPROCESSING TEST")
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
        print(f"\n{label}: Could not load image!")
        continue

    gray = convert_to_grayscale(image)

    resized = resize_image(gray)
    denoised = remove_noise(gray)
    resize_denoised = remove_noise(resized)

    methods = {
        "Original": gray,
        "Resize": resized,
        "Denoise": denoised,
        "Resize + Denoise": resize_denoised,
        "Contrast": enhance_contrast(gray)
    }

    print("\n" + "=" * 80)
    print(f"RESULTS FOR {image_path.name}")
    print("=" * 80)

    for method_name, processed_image in methods.items():

        extracted_text = extract_text(processed_image, psm=6)

        confidence = calculate_ocr_confidence(
            processed_image
        )

        print(f"\n--- {method_name} ---")
        print(f"OCR Confidence: {confidence:.2f}%")
        print("Extracted Text:")
        print(extracted_text)

print("\n" + "=" * 80)
print("DIFFICULT LABEL TEST COMPLETED!")
print("=" * 80)
