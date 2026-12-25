import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tests.test_ingredient_vs_marketing import extract_ingredient_text


test_cases = [
    {
        "name": "Marketing before ingredients",
        "text": "Delicious and crunchy!\nINGREDIENTS: Wheat flour, sugar, cocoa.\nNutrition Facts\nCalories 400",
        "expected": "INGREDIENTS: Wheat flour, sugar, cocoa."
    },
    {
        "name": "Nutrition section after ingredients",
        "text": "INGREDIENTS: Milk powder, sugar, cocoa.\nNUTRITION INFORMATION\nProtein 5g\nFat 10g",
        "expected": "INGREDIENTS: Milk powder, sugar, cocoa."
    },
    {
        "name": "Marketing claims after ingredients",
        "text": "INGREDIENTS: Wheat flour, sugar, vegetable oil.\nMARKETING CLAIMS\nNo artificial colors\nRich in taste",
        "expected": "INGREDIENTS: Wheat flour, sugar, vegetable oil."
    },
    {
        "name": "Missing ingredient heading",
        "text": "Premium chocolate biscuits\nDelicious and crunchy\nCalories 450",
        "expected": None
    },
    {
        "name": "Storage instructions after ingredients",
        "text": "INGREDIENTS: Sugar, cocoa, milk solids.\nSTORAGE INSTRUCTIONS\nKeep in a cool place.",
        "expected": "INGREDIENTS: Sugar, cocoa, milk solids."
    }
]


print("=" * 60)
print("ALLERSENSE - INGREDIENT AND MARKETING CASES")
print("=" * 60)

for case in test_cases:

    result = extract_ingredient_text(case["text"])

    status = "PASS" if result == case["expected"] else "FAIL"

    print(f"\nTest: {case['name']}")
    print(f"Expected: {case['expected']}")
    print(f"Actual:   {result}")
    print(f"Result:   {status}")

print("\nTesting complete.")