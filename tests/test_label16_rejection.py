
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.image_quality import validate_image_quality

image_path = project_root / "data" / "sample_labels" / "label16.jpeg"

print("=" * 55)
print("ALLERSENSE - LABEL16 IMAGE REJECTION TEST")
print("=" * 55)

image = cv2.imread(str(image_path))

if image is None:
    print("Image could not be loaded!")
else:
    is_valid = validate_image_quality(image)

    if not is_valid:
        print("\nIMAGE REJECTED!")
        print(
            "We couldn't clearly read the ingredients section."
        )
        print(
            "Please upload a clearer, well-lit image "
            "of the complete ingredients label."
        )
    else:
        print("\nIMAGE ACCEPTED!")
        print("Image quality is sufficient for further checks.")

print("\nTEST COMPLETED!")
