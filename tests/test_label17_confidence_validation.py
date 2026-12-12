
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.image_quality import (
    calculate_ocr_confidence,
    validate_ocr_confidence
)

image_path = (
    project_root / "data" / "sample_labels" / "label17.jpeg"
)

print("=" * 55)
print("ALLERSENSE - LABEL17 OCR CONFIDENCE VALIDATION")
print("=" * 55)

image = cv2.imread(str(image_path))

if image is None:
    print("Image could not be loaded!")

else:
    gray_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    confidence = calculate_ocr_confidence(gray_image)
    is_valid = validate_ocr_confidence(gray_image)

    print("Average OCR confidence:", confidence)
    print("Minimum required confidence: 60")

    if not is_valid:
        print("\nIMAGE REJECTED!")
        print("Ingredient text could not be read reliably.")
        print("Please upload a clearer image of the complete ingredients label.")

    else:
        print("\nIMAGE ACCEPTED!")
        print("OCR confidence is sufficient for further checks.")

print("\nTEST COMPLETED!")
