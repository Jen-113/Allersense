import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tests.test_ingredient_boundary_detection import extract_ingredient_section


test_cases = [
    {
        "name": "Normal ingredient section",
        "text": "INGREDIENTS: Wheat flour, sugar, milk solids.\nNutrition Facts\nCalories 400",
        "expected": "INGREDIENTS: Wheat flour, sugar, milk solids."
    },
    {
        "name": "Ingredient section followed by allergen information",
        "text": "INGREDIENTS: Wheat flour, cocoa, milk powder.\nAllergen Information: Contains milk.",
        "expected": "INGREDIENTS: Wheat flour, cocoa, milk powder."
    },
    {
        "name": "Ingredient section followed by storage instructions",
        "text": "INGREDIENTS: Sugar, cocoa, vegetable oil.\nStorage Instructions: Keep cool.",
        "expected": "INGREDIENTS: Sugar, cocoa, vegetable oil."
    },
    {
        "name": "Missing ingredient heading",
        "text": "Wheat flour, sugar, cocoa powder.",
        "expected": None
    },
    {
        "name": "Marketing text before ingredients",
        "text": "Delicious chocolate biscuits.\nINGREDIENTS: Wheat flour, sugar, cocoa.\nNutrition Information",
        "expected": "INGREDIENTS: Wheat flour, sugar, cocoa."
    }
]


print("=" * 60)
print("ALLERSENSE - INGREDIENT BOUNDARY CASE TESTING")
print("=" * 60)

for case in test_cases:
    result = extract_ingredient_section(case["text"])

    if result == case["expected"]:
        status = "PASS"
    else:
        status = "FAIL"

    print(f"\nTest: {case['name']}")
    print(f"Expected: {case['expected']}")
    print(f"Actual:   {result}")
    print(f"Result:   {status}")

print("\nBoundary case testing complete.")