
import cv2
import pytesseract
import sys
from pathlib import Path
from statistics import mean
from pytesseract import Output

project_folder = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_folder))

from ocr.image_quality import (
    calculate_brightness,
    calculate_sharpness
)
from ocr.text_extractor import extract_text

image_path = (
    project_folder / "data" / "sample_labels" / "label17.jpeg"
)

print("=" * 55)
print("ALLERSENSE - LABEL16 IMAGE VALIDATION TEST")
print("=" * 55)

image = cv2.imread(str(image_path))

if image is None:
    print("ERROR: Image could not be loaded!")

else:
    brightness = calculate_brightness(image)
    sharpness = calculate_sharpness(image)
    extracted_text = extract_text(image)

    ocr_data = pytesseract.image_to_data(
        image,
        config="--oem 3 --psm 6",
        output_type=Output.DICT
    )

    confidences = []

    for word, confidence in zip(
        ocr_data["text"], ocr_data["conf"]
    ):
        word = word.strip()
        confidence = float(confidence)

        if word and confidence >= 0:
            confidences.append(confidence)

    if confidences:
        average_confidence = mean(confidences)

        low_confidence_count = sum(
            confidence < 50 for confidence in confidences
        )

        low_confidence_percentage = (
            low_confidence_count / len(confidences)
        ) * 100

    else:
        average_confidence = 0
        low_confidence_percentage = 100

    print("\nIMAGE QUALITY")
    print("Brightness:", brightness)
    print("Sharpness:", sharpness)
    print("Average OCR confidence:", round(average_confidence, 2))
    print(
        "Low-confidence percentage:",
        round(low_confidence_percentage, 2),
        "%"
    )

    print("\nOCR TEXT")
    print(extracted_text)

    print("\nVALIDATION SUMMARY")
    print("Image loaded successfully.")
    print("Image quality measurements completed.")
    print("OCR extraction completed.")

print("\nTEST COMPLETED!")
