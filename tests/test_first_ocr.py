
import cv2
import pytesseract
from pathlib import Path

# Get the project folder
project_folder = Path(__file__).resolve().parent.parent

# Select our first sample image
image_path = project_folder / "data" / "sample_labels" / "label01.jpeg"

# Load the image
image = cv2.imread(str(image_path))

if image is None:
    print("Error: Could not load image!")
else:
    # Convert image from BGR to RGB
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Extract text using Tesseract OCR
    extracted_text = pytesseract.image_to_string(image_rgb)

    print("FIRST OCR EXTRACTION")
    print("-" * 40)
    print(extracted_text)
    print("-" * 40)
