
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import convert_to_grayscale
from ocr.ingredient_detector import detect_non_food_product

image_path = project_root / "data" / "sample_labels" / "label18.jpeg"

print("=" * 55)
print("ALLERSENSE - LABEL18 NON-FOOD REJECTION TEST")
print("=" * 55)

image = cv2.imread(str(image_path))

if image is None:
    print("Image could not be loaded!")
else:
    gray_image = convert_to_grayscale(image)
    extracted_text = extract_text(gray_image)

    print("\nEXTRACTED OCR TEXT:")
    print(extracted_text)

    if detect_non_food_product(extracted_text):
        print("\nIMAGE REJECTED!")
        print("Non-food cosmetic product detected.")
        print("Food allergen detection cannot be performed.")
    else:
        print("\nNON-FOOD PRODUCT NOT CONFIRMED.")
        print("Further product-category verification is required.")

print("\nTEST COMPLETED!")
