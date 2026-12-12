
import cv2
import pytesseract
from pathlib import Path
from pytesseract import Output

project_folder = Path(__file__).resolve().parent.parent

image_names = ["label02.jpeg", "label13.jpeg", "label17.jpeg"]

for image_name in image_names:

    print("\n" + "=" * 50)
    print("TESTING:", image_name)
    print("=" * 50)

    image_path = (
        project_folder / "data" / "sample_labels" / image_name
    )

    image = cv2.imread(str(image_path))

    if image is None:
        print("Image could not be loaded!")
        continue

    result = pytesseract.image_to_data(
        image,
        config="--oem 3 --psm 6",
        output_type=Output.DICT
    )

    print("\nRECOGNISED WORDS AND CONFIDENCE")
    print("-" * 50)

    for i in range(len(result["text"])):

        word = result["text"][i].strip()
        confidence = float(result["conf"][i])

        if word and confidence >= 0:
            print(f"{word:<25} Confidence: {confidence:.2f}")

print("\nINDIVIDUAL CONFIDENCE TEST COMPLETED!")
