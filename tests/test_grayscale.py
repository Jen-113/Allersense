
import cv2
import sys
from pathlib import Path

print("Starting grayscale test...")

project_folder = Path(__file__).resolve().parent.parent

sys.path.append(str(project_folder / "ocr"))

from image_preprocessing import convert_to_grayscale

image_path = project_folder / "data" / "sample_labels" / "label01.jpeg"

image = cv2.imread(str(image_path))

if image is None:
    print("Error: Image could not be loaded!")

else:
    gray_image = convert_to_grayscale(image)

    print("GRAYSCALE CONVERSION TEST")
    print("-" * 40)
    print("Original image shape:", image.shape)
    print("Grayscale image shape:", gray_image.shape)

    cv2.imshow("Original Image", image)
    cv2.imshow("Grayscale Image", gray_image)

    print("Press any key to close the image windows.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
