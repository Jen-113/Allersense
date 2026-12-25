import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from ocr.text_cleaner import clean_ocr_text


test_cases = [
    (
        "Leading and trailing spaces",
        "  Sugar,   Milk  ",
        "Sugar, Milk"
    ),
    (
        "Tabs between words",
        "Sugar,\t\tMilk",
        "Sugar, Milk"
    ),
    (
        "Multiple empty lines",
        "Sugar\n\n\nMilk",
        "Sugar\nMilk"
    ),
    (
        "Spaces around line breaks",
        " Sugar \n Milk ",
        "Sugar\nMilk"
    ),
    (
        "Ingredient list with messy spacing",
        "INGREDIENTS:  Sugar,  Milk\n  Cocoa Powder,   Butter ",
        "INGREDIENTS: Sugar, Milk\nCocoa Powder, Butter"
    ),
    (
        "Preserve meaningful line breaks",
        "Sugar, Milk\nCocoa Powder\nButter",
        "Sugar, Milk\nCocoa Powder\nButter"
    ),
    (
        "Empty input",
        "",
        ""
    ),
    (
        "None input",
        None,
        None
    )
]


print("=" * 60)
print("ALLERSENSE - TEXT CLEANER IMPROVEMENT TESTS")
print("=" * 60)

passed = 0
failed = 0

for name, input_text, expected in test_cases:

    result = clean_ocr_text(input_text)

    if result == expected:
        print(f"PASS: {name}")
        passed += 1
    else:
        print(f"FAIL: {name}")
        print("Expected:", repr(expected))
        print("Got:", repr(result))
        failed += 1

print("\nTotal Tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)