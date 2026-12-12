
import cv2
import pytesseract
import sys
from pathlib import Path
from statistics import mean
from pytesseract import Output

project_folder = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_folder))

from ocr.image_preprocessing import convert_to_grayscale

image_names = ["label02.jpeg", "label13.jpeg", "label17.jpeg"]

for image_name in image_names:

    print("\n" + "=" * 50)
    print("TESTING:", image_name)
    print("=" * 50)

    image_path = (
        project_folder / "data" / "sample_labels" / image_name
    )

    image = cv2.imread(str(image_path))

    if image is None:
        print("Error: Image could not be loaded!")
        continue

    gray_image = convert_to_grayscale(image)

    versions = {
        "ORIGINAL IMAGE": image,
        "GRAYSCALE IMAGE": gray_image
    }

    for version_name, processed_image in versions.items():

        result = pytesseract.image_to_data(
            processed_image,
            config="--oem 3 --psm 6",
            output_type=Output.DICT
        )

        valid_confidences = []
        low_confidence_words = []

        for i in range(len(result["text"])):

            word = result["text"][i].strip()
            confidence = float(result["conf"][i])

            if word and confidence >= 0:
                valid_confidences.append(confidence)

                if confidence < 50:
                    low_confidence_words.append(word)

        print("\n", version_name)
        print("-" * 40)

        if valid_confidences:
            print("Words detected:", len(valid_confidences))
            print(
                "Average OCR confidence:",
                round(mean(valid_confidences), 2)
            )
            print("Low-confidence words:", low_confidence_words)
            low_confidence_percentage = (len(low_confidence_words) / len(valid_confidences)
            ) * 100

            print(
                "Low-confidence percentage:",
                round(low_confidence_percentage, 2),
                "%"
            )
        else:
            print("No readable words detected.")

print("\nOCR CONFIDENCE TEST COMPLETED!")
