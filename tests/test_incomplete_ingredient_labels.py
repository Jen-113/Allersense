
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.ingredient_detector import detect_ingredient_section


print("=" * 60)
print("ALLERSENSE - INCOMPLETE INGREDIENT LABEL TESTING")
print("=" * 60)

test_cases = [
    {
        "name": "Complete ingredient list",
        "text": "Ingredients: Milk, Sugar, Cocoa, Butter",
        "expected": True
    },
    {
        "name": "Ingredient list cut off",
        "text": "Ingredients: Milk, Sugar, Cocoa, But",
        "expected": True
    },
    {
        "name": "Missing ingredient heading",
        "text": "Milk, Sugar, Cocoa, Butter",
        "expected": False
    },
    {
        "name": "Ingredients heading with no content",
        "text": "Ingredients:",
        "expected": False
    },
    {
        "name": "Partial OCR text",
        "text": "Ingredients: Milk, Sug",
        "expected": True
    }
]

passed = 0

for case in test_cases:

    result = detect_ingredient_section(case["text"])

    success = (result is not None) == case["expected"]

    if success:
        passed += 1

    print("\nTest:", case["name"])
    print("Input:", case["text"])
    print("Ingredient section detected:", result is not None)
    print("Expected:", case["expected"])
    print("Result:", "PASS" if success else "FAIL")

print("\n" + "=" * 60)
print("TEST SUMMARY")
print("=" * 60)
print("Passed:", passed, "/", len(test_cases))
