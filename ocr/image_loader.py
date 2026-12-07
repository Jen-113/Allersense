
import cv2
import os


def load_image(image_path):

    # Check whether the image exists
    if not os.path.exists(image_path):
        print("Error: Image file not found!")
        return None

    # Load the image
    image = cv2.imread(image_path)

    # Check whether OpenCV successfully loaded it
    if image is None:
        print("Error: Unable to read the image!")
        return None

    print("Image loaded successfully!")
    print("Image dimensions:", image.shape)

    return image
