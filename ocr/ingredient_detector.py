
from difflib import SequenceMatcher
import re


def detect_ingredient_section(extracted_text):
    """
    Detect an ingredient heading in OCR text.
    Handles common OCR spelling mistakes and spacing errors.
    """

    if not extracted_text or not extracted_text.strip():
        return False

    text = extracted_text.lower()

    ingredient_keywords = [
        "ingredients",
        "ingredient",
        "gredients",
        "ingredlents",
        "ing redients"
    ]

    # Check for known ingredient keywords
    for keyword in ingredient_keywords:
        if keyword in text:
            return True

    # Check OCR text line by line
    lines = text.splitlines()

    reference_words = ["ingredient", "ingredients"]

    for line in lines:
        cleaned_line = re.sub(r"[^a-z]", "", line)

        if not cleaned_line:
            continue

        for reference in reference_words:
            similarity = SequenceMatcher(
                None,
                cleaned_line,
                reference
            ).ratio()

            if similarity >= 0.75:
                return True

    return False


def detect_non_food_product(extracted_text):
    """
    Identify common cosmetic and personal-care product indicators.
    This is a basic keyword-based detection method.
    """

    if not extracted_text:
        return False

    text = extracted_text.lower()

    non_food_keywords = [
        "rosemary oil",
        "hair oil",
        "hair serum",
        "shampoo",
        "conditioner",
        "body lotion",
        "face cream",
        "face mask",
        "sheet mask",
        "face wash",
        "body wash",
        "moisturizer",
        "skin care",
        "skincare",
        "cosmetic",
        "external use only",
        "for external use only"
    ]

    cosmetic_indicators = [
        "not tested on animals",
        "no sulphate",
        "no sulfate",
        "no silicone",
        "no parabens",
        "no phthalate",
        "your face",
        "your skin",
        "sheet mask"
    ]

    # Check direct product-category keywords
    for keyword in non_food_keywords:
        if keyword in text:
            return True

    # Require at least two cosmetic indicators
    matches = sum(
        1 for keyword in cosmetic_indicators
        if keyword in text
    )

    return matches >= 2
