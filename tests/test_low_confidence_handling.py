import sys
from pathlib import Path
import cv2

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.image_quality import (
    calculate_ocr_confidence,
    validate_ocr_confidence
)

image_path = (
    project_root / "data" / "sample_labels" / "label17.jpeg"
)

print("=" * 60)
print("ALLERSENSE - LOW OCR CONFIDENCE HANDLING")
print("=" * 60)

image = cv2.imread(str(image_path))

if image is None:
    print("Image could not be loaded!")

else:
    gray_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    confidence = calculate_ocr_confidence(gray_image)

    is_valid = validate_ocr_confidence(
        gray_image,
        minimum_confidence=60
    )

    print("OCR Confidence:", confidence)
    print("Minimum Required Confidence: 60")

    if confidence < 60:
        print("\nLOW CONFIDENCE DETECTED!")
        print("OCR text may be unreliable.")
        print("Ingredient names must not be guessed or silently corrected.")
        print("Please upload a clearer image of the complete ingredients label.")

    if not is_valid:
        print("\nIMAGE REJECTED!")
    else:
        print("\nIMAGE ACCEPTED!")

print("\nTEST COMPLETED!")