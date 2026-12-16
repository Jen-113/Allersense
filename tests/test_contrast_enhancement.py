
import cv2
import pytesseract
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import (
    convert_to_grayscale,
    enhance_contrast
)
from ocr.ingredient_detector import detect_ingredient_section


def calculate_confidence(image):

    data = pytesseract.image_to_data(
        image,
        config="--oem 3 --psm 6",
        output_type=pytesseract.Output.DICT
    )

    scores = [
        float(conf)
        for conf in data["conf"]
        if float(conf) >= 0
    ]

    if not scores:
        return 0

    return round(sum(scores) / len(scores), 2)


image_folder = project_root / "data" / "sample_labels"

print("=" * 90)
print("ALLERSENSE - CONTRAST ENHANCEMENT COMPARISON")
print("=" * 90)

print(
    f"{'IMAGE':<18}"
    f"{'ORIGINAL':<15}"
    f"{'ENHANCED':<15}"
    f"{'DIFFERENCE':<15}"
    f"{'HEADING RESULT'}"
)

print("-" * 90)

original_wins = 0
enhanced_wins = 0
equal_results = 0

for image_path in sorted(image_folder.glob("*")):

    if image_path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        continue

    image = cv2.imread(str(image_path))

    if image is None:
        print(f"{image_path.name:<18} IMAGE LOAD FAILED")
        continue

    gray_image = convert_to_grayscale(image)

    enhanced_image = enhance_contrast(gray_image)

    original_text = extract_text(gray_image, psm=6)
    enhanced_text = extract_text(enhanced_image, psm=6)

    original_confidence = calculate_confidence(gray_image)
    enhanced_confidence = calculate_confidence(enhanced_image)

    difference = round(
        enhanced_confidence - original_confidence, 2
    )

    original_heading = detect_ingredient_section(original_text)
    enhanced_heading = detect_ingredient_section(enhanced_text)

    if original_heading == enhanced_heading:
        heading_result = "SAME"
    else:
        heading_result = "DIFFERENT"

    if difference > 0:
        enhanced_wins += 1
    elif difference < 0:
        original_wins += 1
    else:
        equal_results += 1

    print(
        f"{image_path.name:<18}"
        f"{original_confidence:<15}"
        f"{enhanced_confidence:<15}"
        f"{difference:<15}"
        f"{heading_result}"
    )

print("-" * 90)
print("FINAL SUMMARY")
print("-" * 90)

print("Enhanced confidence higher:", enhanced_wins)
print("Original confidence higher:", original_wins)
print("Equal confidence:", equal_results)

print("=" * 90)
print("COMPARISON COMPLETED!")
print("=" * 90)
