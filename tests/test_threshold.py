
import cv2
import sys
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

sys.path.append(str(project_folder / "ocr"))

from image_preprocessing import apply_threshold

image_path = project_folder / "data" / "sample_labels" / "label01.jpeg"

image = cv2.imread(str(image_path))

if image is None:
    print("Error: Image could not be loaded!")

else:
    threshold_image = apply_threshold(image)

    print("IMAGE THRESHOLDING TEST")
    print("-" * 40)
    print("Original dimensions:", image.shape)
    print("Threshold image dimensions:", threshold_image.shape)

    cv2.imshow("Original Image", image)
    cv2.imshow("Threshold Image", threshold_image)

    print("Press any key to close the windows.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
