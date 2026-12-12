
import cv2
import pytesseract
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.image_preprocessing import convert_to_grayscale

image_folder = project_root / "data" / "sample_labels"

for number in range(22, 27):
    image_path = image_folder / f"label{number}.png"

    print("\n" + "=" * 50)
    print(f"TESTING: {image_path.name}")
    print("=" * 50)

    image = cv2.imread(str(image_path))

    if image is None:
        print("Image could not be loaded!")
        continue

    gray_image = convert_to_grayscale(image)

    data = pytesseract.image_to_data(
        gray_image,
        config="--oem 3 --psm 6",
        output_type=pytesseract.Output.DICT
    )

    confidences = []

    for word, confidence in zip(
        data["text"], data["conf"]
    ):
        word = word.strip()

        try:
            confidence = float(confidence)
        except ValueError:
            continue

        if word and confidence >= 0:
            confidences.append((word, confidence))

    if confidences:
        average = sum(c for _, c in confidences) / len(confidences)

        print("Words detected:", len(confidences))
        print("Average confidence:", round(average, 2))

        print("\nIngredient-related OCR words:")
        for word, confidence in confidences:
            if confidence < 50:
                print(f"{word}: {confidence}")
    else:
        print("No confident words detected.")
