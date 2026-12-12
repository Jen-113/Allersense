
import cv2
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

image_names = [
    "label02.jpeg",
    "label13.jpeg",
    "label17.jpeg"
]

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

    gray_image = cv2.cvtColor(
        image, cv2.COLOR_BGR2GRAY
    )

    # Measure average brightness
    brightness = gray_image.mean()

    # Measure image sharpness
    blur_score = cv2.Laplacian(
        gray_image, cv2.CV_64F
    ).var()

    print("Image dimensions:", image.shape)
    print("Average brightness:", round(brightness, 2))
    print("Sharpness score:", round(blur_score, 2))

print("\nIMAGE QUALITY TEST COMPLETED!")
