
import pytesseract


def extract_text(image):
    """
    Extract text from a preprocessed food label image
    using Tesseract OCR.
    """

    if image is None:
        print("Error: No image provided for OCR!")
        return None

    extracted_text = pytesseract.image_to_string(
        image,
        config="--oem 3 --psm 6"
    )

    return extracted_text
