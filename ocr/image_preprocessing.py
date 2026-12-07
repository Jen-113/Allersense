
import cv2


def convert_to_grayscale(image):

    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    return gray_image


def resize_image(image, target_width=1000):

    height, width = image.shape[:2]

    # Calculate the new height while preserving aspect ratio
    ratio = target_width / width
    new_height = int(height * ratio)

    resized_image = cv2.resize(
        image,
        (target_width, new_height),
        interpolation=cv2.INTER_CUBIC
    )

    return resized_image

def remove_noise(image):

    denoised_image = cv2.fastNlMeansDenoising(
        image,
        None,
        10,
        7,
        21
    )

    return denoised_image

def apply_threshold(image):

    # Convert image to grayscale first
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply binary thresholding
    _, threshold_image = cv2.threshold(
        gray_image,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    return threshold_image


