
import re


def clean_ocr_text(text):

    if text is None:
        return None

    if not text.strip():
        return ""

    # Remove unnecessary spaces at the beginning and end of lines
    lines = [
        line.strip()
        for line in text.splitlines()
    ]

    # Remove empty lines
    lines = [
        line
        for line in lines
        if line
    ]

    # Replace multiple spaces with a single space
    cleaned_lines = [
        re.sub(r"\s+", " ", line)
        for line in lines
    ]

    # Join the remaining lines
    cleaned_text = "\n".join(cleaned_lines)

    return cleaned_text
