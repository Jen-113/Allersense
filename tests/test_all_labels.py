
import cv2
import sys
from pathlib import Path

# Add project root to Python's search path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

# Import required functions
from ocr.text_extractor import extract_text
from ocr.ingredient_detector import (
    detect_ingredient_section,
    detect_non_food_product
)
from ocr.image_quality import (
    validate_image_quality,
    validate_ocr_confidence
)
from ocr.image_preprocessing import convert_to_grayscale

# Folder containing sample labels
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

    # Load image
    image = cv2.imread(str(image_path))

    if image is None:
        print("Image could not be loaded!")
        failed_images += 1
        continue

    loaded_images += 1

    # Convert image to grayscale
    gray_image = convert_to_grayscale(image)

    # Extract OCR text
    extracted_text = extract_text(gray_image)

    # Step 1: Check for non-food products
    if detect_non_food_product(extracted_text):
        print("IMAGE REJECTED!")
        print("Non-food cosmetic product detected.")
        print("Food allergen detection cannot be performed.")
        ingredient_missing += 1
        continue

    # Step 2: Check image quality
    if not validate_image_quality(image):
        print("IMAGE REJECTED!")
        print(
            "We couldn't clearly read the ingredients section."
        )
        print(
            "Please upload a clearer, well-lit image "
            "of the complete ingredients label."
        )
        ingredient_missing += 1
        continue

    # Step 3: Check OCR confidence
    if not validate_ocr_confidence(gray_image):
        print("IMAGE REJECTED!")
        print(
            "We couldn't clearly read the ingredients section."
        )
        print(
            "Please upload a clearer, well-lit image "
            "of the complete ingredients label."
        )
        ingredient_missing += 1
        continue

    # Step 4: Check for ingredient section
    if detect_ingredient_section(extracted_text):
        print("Ingredient section detected!")
        ingredient_found += 1

    else:
        print("Ingredient information not found.")
        print(
            "Please upload a clear image of the back "
            "of the package showing the complete ingredients list."
        )

        print("\nOCR TEXT FOR INSPECTION:")
        print(extracted_text)

        ingredient_missing += 1


# Final summary
print("\n========== FINAL SUMMARY ==========")
print("Total images:", total_images)
print("Successfully loaded:", loaded_images)
print("Ingredient sections detected:", ingredient_found)
print("Ingredient information missing:", ingredient_missing)
print("Failed image loads:", failed_images)
