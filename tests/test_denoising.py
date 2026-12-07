
import cv2
import sys
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

sys.path.append(str(project_folder / "ocr"))

from image_preprocessing import remove_noise

image_path = project_folder / "data" / "sample_labels" / "label01.jpeg"

image = cv2.imread(str(image_path))

if image is None:
    print("Error: Image could not be loaded!")

else:
    denoised_image = remove_noise(image)

    print("DENOISING TEST")
    print("-" * 40)
    print("Original dimensions:", image.shape)
    print("Denoised dimensions:", denoised_image.shape)

    cv2.imshow("Original Image", image)
    cv2.imshow("Denoised Image", denoised_image)

    print("Press any key to close the windows.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
