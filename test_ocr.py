import pytesseract
import cv2
import PIL
import pandas as pd

print("OpenCV version:", cv2.__version__)
print("Pillow version:", PIL.__version__)
print("Pandas version:", pd.__version__)

print("Tesseract version:")
print(pytesseract.get_tesseract_version())

print("\nAll OCR libraries are working!")
