
import cv2
import pytesseract
import sys
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(project_folder))

from ocr.image_preprocessing import (
    convert_to_grayscale,
    resize_image,
    remove_noise,
    apply_threshold
)

# Test the two difficult food labels
image_names = ["label13.jpeg", "label17.jpeg"]

for image_name in image_names:

    print("\n" + "=" * 60)
    print("TESTING:", image_name)
    print("=" * 60)

    image_path = (
        project_folder / "data" / "sample_labels" / image_name
    )

    image = cv2.imread(str(image_path))

    if image is None:
        print("Error: Image could not be loaded!")
        continue

    # Create different versions of the image
    gray_image = convert_to_grayscale(image)
    resized_image = resize_image(image)
    denoised_image = remove_noise(image)
    threshold_image = apply_threshold(image)

    versions = {
        "ORIGINAL IMAGE": image,
        "GRAYSCALE IMAGE": gray_image,
        "RESIZED IMAGE": resized_image,
        "DENOISED IMAGE": denoised_image,
        "THRESHOLD IMAGE": threshold_image
    }

    for name, processed_image in versions.items():

        extracted_text = pytesseract.image_to_string(
            processed_image,
            config="--oem 3 --psm 6"
        )

        print("\n", name)
        print("-" * 50)
        print(extracted_text)

print("\nOCR COMPARISON COMPLETED!")
