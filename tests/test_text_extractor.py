
import cv2
import sys
from pathlib import Path

# Add the main project folder to Python's search path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

# Import required functions
from ocr.text_extractor import extract_text
from ocr.ingredient_detector import detect_ingredient_section

# Load a sample food label
image_path = project_root / "data" / "sample_labels" / "label01.jpeg"
image = cv2.imread(str(image_path))

if image is None:
    print("Error: Could not load the sample image!")

else:
    print("Image loaded successfully!")

    # Extract text using our OCR function
    extracted_text = extract_text(image)

    print("\nEXTRACTED TEXT")
    print("--------------------------")
    print(extracted_text)
    print("--------------------------")

    # Check whether ingredients are present
    print("\nINGREDIENT SECTION CHECK")
    print("--------------------------")

    if detect_ingredient_section(extracted_text):
        print("Ingredient section detected!")
    else:
        print("Ingredient information not found.")
        print("Please upload an image of the ingredients label.")

# Test empty image handling
print("\nTESTING EMPTY IMAGE")
print("--------------------------")

result = extract_text(None)
print("Result:", result)
