
import cv2


def convert_to_grayscale(image):

    if image is None:
        return None

    gray_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    return gray_image


def resize_image(image, target_width=1000):

    if image is None:
        return None

    height, width = image.shape[:2]

    if width == 0:
        return None

    ratio = target_width / width
    new_height = int(height * ratio)

    resized_image = cv2.resize(
        image,
        (target_width, new_height),
        interpolation=cv2.INTER_CUBIC
    )

    return resized_image


def remove_noise(image):

    if image is None:
        return None

    if len(image.shape) == 3:
        image = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

    denoised_image = cv2.fastNlMeansDenoising(
        image,
        None,
        10,
        7,
        21
    )

    return denoised_image


def apply_threshold(image):

    if image is None:
        return None

    if len(image.shape) == 3:
        gray_image = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )
    else:
        gray_image = image

    _, threshold_image = cv2.threshold(
        gray_image,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    return threshold_image


def enhance_contrast(image):

    if image is None:
        return None

    if len(image.shape) == 3:
        gray_image = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )
    else:
        gray_image = image

    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )

    enhanced_image = clahe.apply(gray_image)

    return enhanced_image
