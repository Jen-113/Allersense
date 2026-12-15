
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ocr.ingredient_detector import detect_ingredient_section


test_cases = [
    (
        "Genuine ingredient heading",
        "INGREDIENTS: WATER, MILK, SUGAR, SALT",
        True
    ),
    (
        "Marketing sentence",
        "Made with carefully selected natural ingredients for you.",
        False
    ),
    (
        "Nutrition information",
        "NUTRITION INFORMATION: Energy, Protein, Fat, Sugar",
        False
    ),
    (
        "Random OCR text",
        "XQZ 1234 AB## PQR 7890",
        False
    )
]

print("=" * 65)
print("ALLERSENSE - INGREDIENT FALSE POSITIVE VALIDATION")
print("=" * 65)

passed = 0

for name, text, expected in test_cases:

    result = detect_ingredient_section(text)

    status = "PASS" if result == expected else "FAIL"

    if result == expected:
        passed += 1

    print(f"\nTest: {name}")
    print(f"Expected: {expected}")
    print(f"Actual: {result}")
    print(f"Result: {status}")

print("\n" + "=" * 65)
print(f"TESTS PASSED: {passed}/{len(test_cases)}")
print("=" * 65)
