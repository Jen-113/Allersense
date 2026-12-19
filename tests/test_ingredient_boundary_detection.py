import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ocr.text_cleaner import clean_ocr_text


def extract_ingredient_section(text):

    if not text:
        return None

    lines = text.splitlines()

    start = -1

    for i, line in enumerate(lines):

        if "INGREDIENTS" in line.upper():
            start = i
            break

    if start == -1:
        return None

    ingredient_lines = []

    for line in lines[start:]:

        upper_line = line.upper()

        if any(keyword in upper_line for keyword in [
            "NUTRITION FACTS",
            "NUTRITION INFORMATION",
            "ALLERGEN INFORMATION",
            "CONTAINS:",
            "STORAGE INSTRUCTIONS"
        ]):
            break

        ingredient_lines.append(line)

    return clean_ocr_text("\n".join(ingredient_lines))


test_text = """
CHOCOLATE BISCUITS
Delicious and crunchy
INGREDIENTS: Wheat flour, sugar, cocoa powder, milk solids, vegetable oil.
NUTRITION FACTS
Calories 450
Protein 6g
Marketing message: Enjoy every bite!
"""

result = extract_ingredient_section(test_text)

print("=" * 60)
print("ALLERSENSE - INGREDIENT BOUNDARY DETECTION")
print("=" * 60)
print("\nExtracted Ingredient Section:")
print(result)
print("\nBoundary test complete.")