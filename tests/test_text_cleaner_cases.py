
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_cleaner import clean_ocr_text


test_cases = [
    "  INGREDIENTS: SUGAR, MILK   \n\n  WATER, SALT  ",
    "SUGAR     MILK      WATER",
    "\n\nINGREDIENTS:\n\nSUGAR, MILK\n\n\nWATER\n",
    "PALM OIL,\nCOCOA SOLIDS,\nSUGAR",
    "",
    None
]

print("=" * 70)
print("ALLERSENSE - TEXT CLEANER TEST CASES")
print("=" * 70)

for index, original_text in enumerate(test_cases, start=1):

    cleaned_text = clean_ocr_text(original_text)

    print(f"\nTEST CASE {index}")
    print("-" * 40)
    print("Original:", repr(original_text))
    print("Cleaned: ", repr(cleaned_text))

print("\n" + "=" * 70)
print("TEXT CLEANER TESTING COMPLETED!")
print("=" * 70)
