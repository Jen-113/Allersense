
import cv2
import pytesseract


def calculate_brightness(image):
    """
    Calculate the average brightness of an image.
    """

    if image is None:
        return None

    gray_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    brightness = gray_image.mean()

    return round(float(brightness), 2)


def calculate_sharpness(image):
    """
    Calculate image sharpness using Laplacian variance.
    """

    if image is None:
        return None

    gray_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    sharpness = cv2.Laplacian(
        gray_image,
        cv2.CV_64F
    ).var()

    return round(float(sharpness), 2)


def calculate_ocr_confidence(image):
    """
    Calculate average OCR confidence from detected words.
    """

    if image is None:
        return 0

    data = pytesseract.image_to_data(
        image,
        output_type=pytesseract.Output.DICT
    )

    scores = [
        float(confidence)
        for confidence in data["conf"]
        if float(confidence) >= 0
    ]

    if not scores:
        return 0

    return round(sum(scores) / len(scores), 2)


def validate_image_quality(image):
    """
    Reject extremely dark, blurry or poorly recognized images.
    """

    brightness = calculate_brightness(image)
    sharpness = calculate_sharpness(image)

    if brightness is None or sharpness is None:
        return False

    if brightness < 25 or sharpness < 20:
        return False

    return True


def validate_ocr_confidence(image, minimum_confidence=60):
    """
    Reject images with low average OCR confidence.
    """

    confidence = calculate_ocr_confidence(image)

    return confidence >= minimum_confidence
