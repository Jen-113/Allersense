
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
from ocr.ingredient_detector import detect_ingredient_section
from ocr.image_quality import calculate_ocr_confidence

image_folder = project_root / "data" / "sample_labels"

print("=" * 75)
print("ALLERSENSE - NOISE REMOVAL COMPARISON")
print("=" * 75)

print(
    f"{'IMAGE':<18}"
    f"{'ORIGINAL':<15}"
    f"{'DENOISED':<15}"
    f"{'DIFFERENCE':<15}"
    f"{'HEADING RESULT'}"
)

print("-" * 75)

denoised_higher = 0
original_higher = 0
equal = 0
heading_changed = 0
total_difference = 0
image_count = 0

for image_path in sorted(image_folder.iterdir()):

    if image_path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        continue

    image = cv2.imread(str(image_path))

    if image is None:
        print(f"Could not load {image_path.name}")
        continue

    gray_image = convert_to_grayscale(image)
    denoised_image = remove_noise(gray_image)

    original_text = extract_text(gray_image, psm=6)
    denoised_text = extract_text(denoised_image, psm=6)

    original_confidence = calculate_ocr_confidence(
        gray_image
    )

    denoised_confidence = calculate_ocr_confidence(
        denoised_image
    )

    difference = denoised_confidence - original_confidence

    original_heading = detect_ingredient_section(
        original_text
    )

    denoised_heading = detect_ingredient_section(
        denoised_text
    )

    heading_result = (
        "SAME"
        if original_heading == denoised_heading
        else "DIFFERENT"
    )

    if difference > 0:
        denoised_higher += 1
    elif difference < 0:
        original_higher += 1
    else:
        equal += 1

    if original_heading != denoised_heading:
        heading_changed += 1

    total_difference += difference
    image_count += 1

    print(
        f"{image_path.name:<18}"
        f"{original_confidence:<15.2f}"
        f"{denoised_confidence:<15.2f}"
        f"{difference:<15.2f}"
        f"{heading_result}"
    )

print("\n" + "=" * 75)
print("FINAL SUMMARY")
print("=" * 75)

print(f"Images tested: {image_count}")
print(f"Denoised confidence higher: {denoised_higher}")
print(f"Original confidence higher: {original_higher}")
print(f"Equal confidence: {equal}")
print(f"Ingredient heading changed: {heading_changed}")

if image_count > 0:
    average_difference = total_difference / image_count
    print(f"Average confidence change: {average_difference:.2f}")

