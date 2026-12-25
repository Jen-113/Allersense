
from difflib import SequenceMatcher
import re




def detect_ingredient_section(extracted_text):
    """
    Detect ingredient headings despite OCR errors,
    split words and damaged headings.
    """

    if not extracted_text or not extracted_text.strip():
        return False

    lines = extracted_text.lower().splitlines()

    reference_words = ["ingredient", "ingredients"]

    food_terms = [
        "water", "milk", "sugar", "salt", "oil",
        "flour", "starch", "cocoa", "butter",
        "protein", "wheat", "preservative",
        "stabilizers", "stabilizer", "emulsifier"
    ]

    cleaned_lines = [
        re.sub(r"[^a-z]", "", line)
        for line in lines
    ]

    # 1. Detect exact or fuzzy ingredient headings
    for i, line in enumerate(lines):

        cleaned = cleaned_lines[i]

        if not cleaned:
            continue

        if any(cleaned.startswith(word) for word in reference_words):
            return True

        for word in reference_words:

            candidate = cleaned[:len(word) + 2]

            similarity = SequenceMatcher(
                None, candidate, word
            ).ratio()

            if ":" in line and similarity >= 0.60:
                return True

    # 2. Detect headings split across nearby OCR lines
    for i in range(len(cleaned_lines)):

        for j in range(i + 1, min(i + 4, len(cleaned_lines))):

            combined = cleaned_lines[i] + cleaned_lines[j]

            for word in reference_words:

                similarity = SequenceMatcher(
                    None, combined, word
                ).ratio()

                if similarity >= 0.75:
                    return True

    # 3. Detect damaged headings followed by ingredient-like text
    for line in lines:

        if ":" not in line:
            continue

        heading, content = line.split(":", 1)

        cleaned_heading = re.sub(
            r"[^a-z]", "", heading
        )

        cleaned_content = re.sub(
            r"[^a-z]", " ", content
        )

        similarity = max(
            SequenceMatcher(
                None, cleaned_heading, word
            ).ratio()
            for word in reference_words
        )

        content_words = cleaned_content.split()

        matches = sum(
            1 for word in food_terms
            if word in content_words
        )

        if similarity >= 0.45 and matches >= 2:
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

    for keyword in non_food_keywords:
        if keyword in text:
            return True

    matches = sum(
        1 for keyword in cosmetic_indicators
        if keyword in text
    )

    return matches >= 2
def validate_ingredient_section(extracted_text):
    """
    Check whether an ingredient heading has readable text after it.

    This does not guarantee that the complete ingredient list
    has been captured from the package.
    """

    if not extracted_text or not extracted_text.strip():
        return False

    lines = extracted_text.lower().splitlines()

    for line in lines:

        if "ingredient" not in line:
            continue

        if ":" in line:

            heading, content = line.split(":", 1)

            if "ingredient" in heading and content.strip():
                return True

        else:

            heading = line.strip()

            if heading in ["ingredient", "ingredients"]:
                continue

            if heading.startswith("ingredients "):
                return True

    return False
