
import cv2
import pytesseract
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.image_preprocessing import convert_to_grayscale
from ocr.text_extractor import extract_text


def rotate_image(image, angle):

    height, width = image.shape[:2]

    center = (width // 2, height // 2)

    matrix = cv2.getRotationMatrix2D(center, angle, 1.0)

    cos = abs(matrix[0, 0])
    sin = abs(matrix[0, 1])

    new_width = int((height * sin) + (width * cos))
    new_height = int((height * cos) + (width * sin))

    matrix[0, 2] += (new_width / 2) - center[0]
    matrix[1, 2] += (new_height / 2) - center[1]

    return cv2.warpAffine(
        image,
        matrix,
        (new_width, new_height),
        borderValue=255
    )


def calculate_confidence(image):

    data = pytesseract.image_to_data(
        image,
        config="--oem 3 --psm 6",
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


image_path = project_root / "data" / "sample_labels" / "label15.jpeg"

image = cv2.imread(str(image_path))

if image is None:
    print("Image could not be loaded!")
    exit()

gray_image = convert_to_grayscale(image)

print("=" * 65)
print("ALLERSENSE - IMAGE ROTATION COMPARISON")
print("=" * 65)

print("Original confidence:", calculate_confidence(gray_image))

for angle in [-40, -35, -30, 30, 35, 40]:

    rotated_image = rotate_image(gray_image, angle)

    confidence = calculate_confidence(rotated_image)
    if angle == 35:
        print("\nOCR TEXT AFTER +35 DEGREE ROTATION:")
        print(extract_text(rotated_image, psm=6))

    print(f"Rotation {angle} degrees: {confidence}")

print("=" * 65)
print("ROTATION COMPARISON COMPLETED!")
print("=" * 65)
