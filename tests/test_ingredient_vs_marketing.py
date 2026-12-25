import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ocr.text_cleaner import clean_ocr_text


def extract_ingredient_text(text):

    if not text:
        return None

    lines = text.splitlines()
    start = -1

    for i, line in enumerate(lines):

        upper_line = line.upper()

        if any(heading in upper_line for heading in [
            "INGREDIENTS:",
            "INGREDIENTS",
            "INGREDIENT LIST:"
        ]):
            start = i
            break

    if start == -1:
        return None

    ingredient_lines = []

    stop_keywords = [
        "NUTRITION FACTS",
        "NUTRITION INFORMATION",
        "NUTRITIONAL INFORMATION",
        "ALLERGEN INFORMATION",
        "STORAGE INSTRUCTIONS",
        "BEST BEFORE",
        "MARKETING CLAIMS"
    ]

    for line in lines[start:]:

        upper_line = line.upper()

        if any(keyword in upper_line for keyword in stop_keywords):
            break

        ingredient_lines.append(line)

    return clean_ocr_text("\n".join(ingredient_lines))


sample_label = """
CHOCOLATE BISCUITS
Delicious and crunchy
Made with premium cocoa
INGREDIENTS: Wheat flour, sugar, cocoa powder, milk solids, vegetable oil.
NUTRITION FACTS
Calories 450
Protein 6g
Enjoy every bite!
"""


result = extract_ingredient_text(sample_label)

print("=" * 60)
print("ALLERSENSE - INGREDIENT VS MARKETING TEXT")
print("=" * 60)

print("\nExtracted Ingredient Text:")
print(result)

print("\nMarketing and nutrition text should not be included.")
print("Test complete.")