
import cv2
import sys
from pathlib import Path

# Add project root to Python's search path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

# Import required functions
from ocr.text_extractor import extract_text
from ocr.ingredient_detector import detect_ingredient_section
from ocr.image_preprocessing import convert_to_grayscale

# Folder containing all 21 sample labels
image_folder = project_root / "data" / "sample_labels"

print("ALLER SENSE - OCR TESTING")
print("==============================")

total_images = 0
loaded_images = 0
ingredient_found = 0
ingredient_missing = 0
failed_images = 0

for image_path in sorted(image_folder.glob("*")):

    if image_path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        continue

    total_images += 1

    print(f"\nTesting: {image_path.name}")

    image = cv2.imread(str(image_path))

    if image is None:
        print("Image could not be loaded!")
        failed_images += 1
        continue

    loaded_images += 1

    # Apply grayscale preprocessing
    gray_image = convert_to_grayscale(image)

    # Extract text from grayscale image
    extracted_text = extract_text(gray_image)

    if detect_ingredient_section(extracted_text):
        print("Ingredient section detected!")
        ingredient_found += 1

    else:
        print("Ingredient information not found.")
        print("Please upload an image of the ingredients label.")

        print("\nOCR TEXT FOR INSPECTION:")
        print(extracted_text)

        ingredient_missing += 1

print("\n========== FINAL SUMMARY ==========")
print("Total images:", total_images)
print("Successfully loaded:", loaded_images)
print("Ingredient sections detected:", ingredient_found)
print("Ingredient information missing:", ingredient_missing)
print("Failed image loads:", failed_images)
