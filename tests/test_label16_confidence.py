
import cv2
import pytesseract
from pathlib import Path
from statistics import mean
from pytesseract import Output

project_folder = Path(__file__).resolve().parent.parent

image_path = (
    project_folder / "data" / "sample_labels" / "label16.jpeg"
)

print("=" * 50)
print("LABEL16 - OCR CONFIDENCE INSPECTION")
print("=" * 50)

image = cv2.imread(str(image_path))

if image is None:
    print("Error: Image could not be loaded!")
else:
    result = pytesseract.image_to_data(
        image,
        config="--oem 3 --psm 6",
        output_type=Output.DICT
    )

    valid_confidences = []

    for word, confidence in zip(
        result["text"], result["conf"]
    ):
        word = word.strip()
        confidence = float(confidence)

        if word and confidence >= 0:
            valid_confidences.append(confidence)
        print(f"{word}: {confidence}")    

    if valid_confidences:
        print("Words detected:", len(valid_confidences))
        print(
            "Average OCR confidence:",
            round(mean(valid_confidences), 2)
        )

        low_confidence = [
            c for c in valid_confidences if c < 50
        ]

        percentage = (
            len(low_confidence) / len(valid_confidences)
        ) * 100

        print(
            "Low-confidence words:",
            len(low_confidence)
        )
        print(
            "Low-confidence percentage:",
            round(percentage, 2),
            "%"
        )
    else:
        print("No readable words detected.")

print("\nTEST COMPLETED!")
