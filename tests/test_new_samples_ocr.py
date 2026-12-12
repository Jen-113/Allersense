
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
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
    extracted_text = extract_text(gray_image)

    print("\nEXTRACTED OCR TEXT:")
    print(extracted_text)
