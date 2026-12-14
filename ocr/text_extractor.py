
import pytesseract


def extract_text(image, psm=6):
    """
    Extract text from a food label image using Tesseract OCR.
    PSM mode can be selected when needed.
    Default mode is PSM 6.
    """

    if image is None:
        print("Error: No image provided for OCR!")
        return None

    extracted_text = pytesseract.image_to_string(
        image,
        config=f"--oem 3 --psm {psm}"
    )

    return extracted_text
