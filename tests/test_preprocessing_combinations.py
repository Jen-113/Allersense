
import cv2
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from ocr.text_extractor import extract_text
from ocr.image_preprocessing import (
    convert_to_grayscale,
    resize_image,
    remove_noise,
    enhance_contrast,
    apply_threshold
)
from ocr.ingredient_detector import detect_ingredient_section
from ocr.image_quality import calculate_ocr_confidence

image_folder = project_root / "data" / "sample_labels"

results = {
    "Original": [],
    "Resize": [],
    "Denoise": [],
    "Contrast": [],
    "Threshold": [],
    "Resize+Denoise": [],
    "Resize+Contrast": [],
    "Denoise+Contrast": [],
    "Resize+Denoise+Contrast": [],
    "Resize+Denoise+Threshold": []
}

heading_counts = {
    name: 0 for name in results
}

better_counts = {
    name: 0 for name in results
}

image_count = 0

print("=" * 90)
print("ALLERSENSE - PREPROCESSING COMBINATIONS")
print("=" * 90)

for image_path in sorted(image_folder.iterdir()):

    if image_path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        continue

    image = cv2.imread(str(image_path))

    if image is None:
        print(f"Could not load {image_path.name}")
        continue

    gray = convert_to_grayscale(image)

    resized = resize_image(gray)
    denoised = remove_noise(gray)
    contrasted = enhance_contrast(gray)
    thresholded = apply_threshold(gray)

    combinations = {
        "Original": gray,
        "Resize": resized,
        "Denoise": denoised,
        "Contrast": contrasted,
        "Threshold": thresholded,
        "Resize+Denoise": remove_noise(resized),
        "Resize+Contrast": enhance_contrast(resized),
        "Denoise+Contrast": enhance_contrast(denoised),
        "Resize+Denoise+Contrast": enhance_contrast(
            remove_noise(resized)
        ),
        "Resize+Denoise+Threshold": apply_threshold(
            remove_noise(resized)
        )
    }

    image_confidences = {}

    for name, processed_image in combinations.items():

        text = extract_text(processed_image, psm=6)

        confidence = calculate_ocr_confidence(
            processed_image
        )

        heading_detected = detect_ingredient_section(text)

        results[name].append(confidence)

        image_confidences[name] = confidence

        if heading_detected:
            heading_counts[name] += 1

    baseline = image_confidences["Original"]

    for name, confidence in image_confidences.items():

        if name != "Original" and confidence > baseline:
            better_counts[name] += 1

    image_count += 1

    print(f"Completed: {image_path.name}")

print("\n" + "=" * 90)
print("FINAL COMPARISON SUMMARY")
print("=" * 90)

print(
    f"{'METHOD':<30}"
    f"{'AVG CONFIDENCE':<20}"
    f"{'CHANGE':<15}"
    f"{'HEADING COUNT':<18}"
    f"{'BETTER IMAGES'}"
)

print("-" * 90)

if image_count > 0:

    baseline_average = sum(results["Original"]) / image_count

    for name, scores in results.items():

        average = sum(scores) / len(scores)

        difference = average - baseline_average

        print(
            f"{name:<30}"
            f"{average:<20.2f}"
            f"{difference:<15.2f}"
            f"{heading_counts[name]:<18}"
            f"{better_counts[name]}"
        )

print("\n" + "=" * 90)
print(f"TOTAL IMAGES TESTED: {image_count}")
print("PREPROCESSING COMPARISON COMPLETED!")
print("=" * 90)
