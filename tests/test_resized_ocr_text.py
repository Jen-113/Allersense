
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import (
    convert_to_grayscale,
    resize_image
)

image_path = project_root / "data" / "sample_labels" / "label15.jpeg"

image = cv2.imread(str(image_path))

if image is None:
    print("Image could not be loaded!")
    exit()

gray_image = convert_to_grayscale(image)
resized_image = resize_image(gray_image)

original_text = extract_text(gray_image, psm=6)
resized_text = extract_text(resized_image, psm=6)

print("=" * 65)
print("ORIGINAL IMAGE OCR TEXT - LABEL15")
print("=" * 65)
print(original_text)

print("\n" + "=" * 65)
print("RESIZED IMAGE OCR TEXT - LABEL15")
print("=" * 65)
print(resized_text)

print("\n" + "=" * 65)
print("TEXT COMPARISON COMPLETED!")
print("=" * 65)
