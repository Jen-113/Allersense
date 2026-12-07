
import cv2
import pytesseract
import sys
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

sys.path.append(str(project_folder / "ocr"))

from image_preprocessing import (
    convert_to_grayscale,
    resize_image,
    remove_noise,
    apply_threshold
)

image_path = project_folder / "data" / "sample_labels" / "label01.jpeg"

image = cv2.imread(str(image_path))

if image is None:
    print("Error: Image could not be loaded!")

else:
    # Create different versions of the image
    gray_image = convert_to_grayscale(image)
    resized_image = resize_image(image)
    denoised_image = remove_noise(image)
    threshold_image = apply_threshold(image)

    # Extract text from each version
    versions = {
        "ORIGINAL IMAGE": image,
        "GRAYSCALE IMAGE": gray_image,
        "RESIZED IMAGE": resized_image,
        "DENOISED IMAGE": denoised_image,
        "THRESHOLD IMAGE": threshold_image
    }

    print("OCR COMPARISON RESULTS")
    print("=" * 50)

    for name, processed_image in versions.items():

        extracted_text = pytesseract.image_to_string(
            processed_image,
            config="--psm 6"
        )

        print("\n", name)
        print("-" * 50)
        print(extracted_text)
