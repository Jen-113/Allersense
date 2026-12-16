
import sys
from pathlib import Path
import cv2

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import convert_to_grayscale
from ocr.ingredient_detector import detect_ingredient_section


image_folder = project_root / "data" / "sample_labels"

print("=" * 75)
print("ALLERSENSE - PSM INGREDIENT DETECTION COMPARISON")
print("=" * 75)

print(f"{'IMAGE':<18}{'PSM 6':<15}{'PSM 11':<15}{'RESULT':<20}")
print("-" * 75)

psm6_count = 0
psm11_count = 0
both_count = 0
neither_count = 0

for image_path in sorted(image_folder.glob("*")):

    if image_path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        continue

    image = cv2.imread(str(image_path))

    if image is None:
        print(f"{image_path.name:<18} IMAGE LOAD FAILED")
        continue

    gray_image = convert_to_grayscale(image)

    text_6 = extract_text(gray_image, psm=6)
    text_11 = extract_text(gray_image, psm=11)

    detected_6 = detect_ingredient_section(text_6)
    detected_11 = detect_ingredient_section(text_11)

    if detected_6:
        psm6_count += 1

    if detected_11:
        psm11_count += 1

    if detected_6 and detected_11:
        both_count += 1
        result = "BOTH"

    elif detected_6:
        result = "PSM 6 ONLY"

    elif detected_11:
        result = "PSM 11 ONLY"

    else:
        neither_count += 1
        result = "NEITHER"

    print(
        f"{image_path.name:<18}"
        f"{str(detected_6):<15}"
        f"{str(detected_11):<15}"
        f"{result:<20}"
    )

print("-" * 75)
print("FINAL SUMMARY")
print("-" * 75)

print(f"PSM 6 detections: {psm6_count}")
print(f"PSM 11 detections: {psm11_count}")
print(f"Detected by both: {both_count}")
print(f"Detected by neither: {neither_count}")

print("=" * 75)
print("COMPARISON COMPLETED!")
print("=" * 75)
