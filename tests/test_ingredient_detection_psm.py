
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import convert_to_grayscale
from ocr.ingredient_detector import detect_ingredient_section


image_names = [
    "label02.jpeg",
    "label13.jpeg",
    "label17.jpeg"
]

psm_modes = [6, 11]

print("=" * 65)
print("ALLERSENSE - INGREDIENT DETECTION PSM VALIDATION")
print("=" * 65)

for image_name in image_names:

    print("\n" + "-" * 65)
    print("TESTING:", image_name)
    print("-" * 65)

    image_path = (
        project_root / "data" / "sample_labels" / image_name
    )

    image = cv2.imread(str(image_path))

    if image is None:
        print("Image could not be loaded!")
        continue

    gray_image = convert_to_grayscale(image)

    for psm in psm_modes:

        extracted_text = extract_text(gray_image, psm=psm)

        detected = detect_ingredient_section(extracted_text)

        print("\nPSM MODE:", psm)
        print("Ingredient section detected:", detected)
        print("OCR TEXT:")
        print(extracted_text)

print("\n" + "=" * 65)
print("INGREDIENT DETECTION VALIDATION COMPLETED!")
print("=" * 65)
