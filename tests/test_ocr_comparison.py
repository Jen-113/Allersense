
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


def calculate_confidence(image, psm):
    data = pytesseract.image_to_data(
        image,
        config=f"--oem 3 --psm {psm}",
        output_type=pytesseract.Output.DICT
    )

    scores = [
        float(conf)
        for conf in data["conf"]
        if float(conf) >= 0
    ]

    if not scores:
        return 0

    return round(sum(scores) / len(scores), 2)


# Test difficult food labels
image_names = ["label02.jpeg", "label13.jpeg", "label17.jpeg"]

# Compare two Tesseract PSM modes
psm_modes = [6, 11]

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

    # Create different image versions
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

    for version_name, processed_image in versions.items():

        for psm in psm_modes:

            extracted_text = pytesseract.image_to_string(
                processed_image,
                config=f"--oem 3 --psm {psm}"
            )

            confidence = calculate_confidence(
                processed_image,
                psm
            )

            print("\n" + "-" * 60)
            print(version_name, "| PSM MODE:", psm)
            print("OCR CONFIDENCE:", confidence)
            print("-" * 60)
            print(extracted_text)

print("\nOCR COMPARISON COMPLETED!")
