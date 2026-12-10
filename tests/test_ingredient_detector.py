
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.ingredient_detector import detect_ingredient_section

# Test 1: Complete ingredient section
text_with_ingredients = """
PEANUT CANDY BAR
Ingredients: Peanut, Cardamom, Jaggery, Sugar
"""

# Test 2: Product name only
text_without_ingredients = """
PEANUT CANDY BAR
"""

# Test 3: Empty OCR output
empty_text = ""

test_cases = [
    ("Ingredients available", text_with_ingredients),
    ("Product name only", text_without_ingredients),
    ("Empty OCR output", empty_text)
]

for test_name, text in test_cases:
    print("\n" + test_name)

    if detect_ingredient_section(text):
        print("Ingredient section detected!")
    else:
        print("Ingredient information not found.")
        print("Please upload an image of the ingredients label.")
