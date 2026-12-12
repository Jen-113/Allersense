
import sys
from pathlib import Path

# Add the main project folder to Python's import path
project_folder = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_folder))

from ocr.image_loader import load_image
from ocr.image_quality import (
    calculate_brightness,
    calculate_sharpness
)

image_names = [
    "label02.jpeg",
    "label13.jpeg",
    "label16.jpeg",
    "label17.jpeg"
]

print("=" * 55)
print("ALLERSENSE - IMAGE QUALITY MODULE TEST")
print("=" * 55)

# Test all four images
for image_name in image_names:

    image_path = project_folder / "data" / "sample_labels" / image_name

    print("\nTesting:", image_name)

    image = load_image(str(image_path))

    if image is not None:

        brightness = calculate_brightness(image)
        sharpness = calculate_sharpness(image)

        print("Brightness:", brightness)
        print("Sharpness:", sharpness)

    else:
        print("Image could not be loaded.")

print("\nTEST COMPLETED!")

# Test invalid image input
print("\nTESTING INVALID IMAGE INPUT")

print("Brightness:", calculate_brightness(None))
print("Sharpness:", calculate_sharpness(None))
