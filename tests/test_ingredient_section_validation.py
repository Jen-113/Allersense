
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.ingredient_detector import validate_ingredient_section


print("=" * 60)
print("ALLERSENSE - INGREDIENT SECTION VALIDATION V2")
print("=" * 60)

test_cases = [
    {
        "name": "Complete ingredient list",
        "text": "Ingredients: Milk, Sugar, Cocoa, Butter",
        "expected": True
    },
    {
        "name": "Cut-off ingredient text",
        "text": "Ingredients: Milk, Sugar, Cocoa, But",
        "expected": True
    },
    {
        "name": "No ingredient heading",
        "text": "Milk, Sugar, Cocoa, Butter",
        "expected": False
    },
    {
        "name": "Empty ingredient heading",
        "text": "Ingredients:",
        "expected": False
    },
    {
        "name": "Partial OCR ingredient text",
        "text": "Ingredients: Milk, Sug",
        "expected": True
    },
    {
        "name": "Empty OCR input",
        "text": "",
        "expected": False
    },
    {
        "name": "Heading and ingredients on separate lines",
        "text": "Ingredients\nMilk, Sugar, Cocoa",
        "expected": False
    }
]

passed = 0
failed = 0

for case in test_cases:

    result = validate_ingredient_section(case["text"])

    success = result == case["expected"]

    if success:
        passed += 1
    else:
        failed += 1

    print("\nTest:", case["name"])
    print("Input:", repr(case["text"]))
    print("Validation result:", result)
    print("Expected result:", case["expected"])
    print("Status:", "PASS" if success else "FAIL")

print("\n" + "=" * 60)
print("VALIDATION V2 SUMMARY")
print("=" * 60)
print("Total tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)
