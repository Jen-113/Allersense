
import cv2
import sys
from pathlib import Path

# Add project root to Python's search path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import convert_to_grayscale

# Load label16
image_path = project_root / "data" / "sample_labels" / "label16.jpeg"
image = cv2.imread(str(image_path))

print("=" * 55)
print("ALLERSENSE - LABEL16 OCR INSPECTION")
print("=" * 55)

if image is None:
    print("Error: Could not load label16.jpeg")

else:
    print("Image loaded successfully!")

    gray_image = convert_to_grayscale(image)

    extracted_text = extract_text(gray_image)

    print("\nEXTRACTED OCR TEXT")
    print("------------------------------")
    print(extracted_text)
    print("------------------------------")

    if extracted_text and extracted_text.strip():
        print("\nOCR returned some text.")
    else:
        print("\nOCR could not extract readable text.")

print("\nTEST COMPLETED!")
