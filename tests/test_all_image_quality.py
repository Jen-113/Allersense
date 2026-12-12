
import cv2
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
image_folder = project_folder / "data" / "sample_labels"

image_paths = sorted(image_folder.glob("*"))

print("=" * 65)
print("ALLERSENSE - IMAGE QUALITY ASSESSMENT")
print("=" * 65)

for image_path in image_paths:

    if image_path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        continue

    image = cv2.imread(str(image_path))

    if image is None:
        print("\n", image_path.name, "- Could not load image")
        continue

    gray_image = cv2.cvtColor(
        image, cv2.COLOR_BGR2GRAY
    )

    brightness = gray_image.mean()

    sharpness = cv2.Laplacian(
        gray_image, cv2.CV_64F
    ).var()

    print("\nImage:", image_path.name)
    print("Brightness:", round(brightness, 2))
    print("Sharpness:", round(sharpness, 2))

print("\nALL IMAGE QUALITY TESTS COMPLETED!")
