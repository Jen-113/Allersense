
import cv2
import pytesseract
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import convert_to_grayscale


def calculate_confidence(image, psm):

    data = pytesseract.image_to_data(
        image,
        config=f"--oem 3 --psm {psm}",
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

print("=" * 65)
print("ALLERSENSE - COMPACT PSM COMPARISON")
print("=" * 65)

print(f"{'IMAGE':<18}{'PSM 6':<15}{'PSM 11':<15}{'DIFFERENCE':<15}")
print("-" * 65)

for image_path in sorted(image_folder.glob("*")):

    if image_path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        continue

    image = cv2.imread(str(image_path))

    if image is None:
        print(f"{image_path.name:<18} IMAGE LOAD FAILED")
        continue

    gray_image = convert_to_grayscale(image)

    # Extract text using both modes
    text_6 = extract_text(gray_image, psm=6)
    text_11 = extract_text(gray_image, psm=11)

    # Calculate confidence using matching PSM modes
    confidence_6 = calculate_confidence(gray_image, 6)
    confidence_11 = calculate_confidence(gray_image, 11)

    difference = round(confidence_11 - confidence_6, 2)

    print(
        f"{image_path.name:<18}"
        f"{confidence_6:<15}"
        f"{confidence_11:<15}"
        f"{difference:<15}"
    )

print("-" * 65)
print("COMPARISON COMPLETED!")
