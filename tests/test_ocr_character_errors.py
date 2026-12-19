
# Day 19 - Common OCR Character Error Analysis

test_cases = [
    {
        "ocr_text": "Olt",
        "expected_text": "OIL",
        "error_type": "Incorrect character recognition"
    },
    {
        "ocr_text": "MLK",
        "expected_text": "MILK",
        "error_type": "Missing character"
    },
    {
        "ocr_text": "SCMMED",
        "expected_text": "CREAMED",
        "error_type": "Distorted word recognition"
    },
    {
        "ocr_text": "PERSERVE",
        "expected_text": "PRESERVE",
        "error_type": "Incorrect character recognition"
    },
    {
        "ocr_text": "ONFECTonyy",
        "expected_text": "CONFECTIONERY",
        "error_type": "Missing and distorted characters"
    }
]


print("=" * 60)
print("ALLERSENSE - COMMON OCR CHARACTER ERROR ANALYSIS")
print("=" * 60)

for index, case in enumerate(test_cases, start=1):

    print(f"\nTest Case {index}")
    print(f"OCR Output     : {case['ocr_text']}")
    print(f"Reference Text : {case['expected_text']}")
    print(f"Error Type     : {case['error_type']}")

    if case["ocr_text"] != case["expected_text"]:
        print("Result         : OCR TEXT MISMATCH")

print("\n" + "=" * 60)
print("Analysis complete.")
print("Uncertain OCR words must not be automatically corrected")
print("or treated as verified ingredient names.")
print("=" * 60)
