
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

    # First check for known ingredient keywords
    for keyword in ingredient_keywords:
        if keyword in text:
            return True

    # Clean OCR text line by line
    lines = text.splitlines()

    reference_words = ["ingredient", "ingredients"]

    for line in lines:

        # Remove punctuation and special characters
        cleaned_line = re.sub(r"[^a-z]", "", line)

        if not cleaned_line:
            continue

        # Check for close spelling matches
        for reference in reference_words:

            similarity = SequenceMatcher(
                None,
                cleaned_line,
                reference
            ).ratio()

            if similarity >= 0.75:
                return True

    return False
