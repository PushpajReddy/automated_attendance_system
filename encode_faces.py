"""
Face Encoding Generator
Loads student images from dataset and generates face encodings
(Uses face_recognition.load_image_file for guaranteed compatibility)
"""

import os
import pickle
import face_recognition
from config import DATASET_DIR, ENCODINGS_FILE


def load_face_encodings():
    """
    Load all student images and generate face encodings
    Returns: Dictionary mapping roll numbers to face encodings
    """
    print("=" * 60)
    print("FACE ENCODING GENERATOR")
    print("=" * 60)

    if not os.path.exists(DATASET_DIR):
        print(f"ERROR: Dataset directory not found: {DATASET_DIR}")
        return None

    encodings_dict = {}
    student_folders = [
        f for f in os.listdir(DATASET_DIR)
        if os.path.isdir(os.path.join(DATASET_DIR, f))
    ]

    if not student_folders:
        print("ERROR: No student folders found in dataset.")
        return None

    print(f"\nFound {len(student_folders)} student folders")
    print("-" * 60)

    total_images = 0
    successful_encodings = 0

    for roll_no in student_folders:
        student_folder = os.path.join(DATASET_DIR, roll_no)
        image_files = [
            f for f in os.listdir(student_folder)
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ]

        if not image_files:
            print(f"\nWARNING: No images found for {roll_no}")
            continue

        print(f"\nProcessing: {roll_no}")
        print(f"  Images found: {len(image_files)}")

        student_encodings = []

        for img_file in image_files:
            img_path = os.path.join(student_folder, img_file)
            total_images += 1

            try:
                # ✅ OFFICIAL & SAFE IMAGE LOADING METHOD
                image = face_recognition.load_image_file(img_path)

                # Detect faces
                face_locations = face_recognition.face_locations(image, model="hog")

                if len(face_locations) == 0:
                    print(f"  WARNING: No face detected in {img_file}")
                    continue

                if len(face_locations) > 1:
                    print(f"  WARNING: Multiple faces detected in {img_file}, using first face")

                # Generate face encoding
                face_encodings = face_recognition.face_encodings(image, face_locations)

                if face_encodings:
                    student_encodings.append(face_encodings[0])
                    successful_encodings += 1
                    print(f"  ✓ Encoded: {img_file}")

            except Exception as e:
                print(f"  ERROR processing {img_file}: {str(e)}")

        if student_encodings:
            encodings_dict[roll_no] = student_encodings
            print(f"  Total encodings for {roll_no}: {len(student_encodings)}")
        else:
            print(f"  ERROR: No valid encodings generated for {roll_no}")

    print("\n" + "=" * 60)
    print("SUMMARY:")
    print(f"  Total students processed: {len(student_folders)}")
    print(f"  Students with valid encodings: {len(encodings_dict)}")
    print(f"  Total images processed: {total_images}")
    print(f"  Successful encodings: {successful_encodings}")
    print("=" * 60)

    return encodings_dict


def save_encodings(encodings_dict):
    """Save encodings to pickle file"""
    if not encodings_dict:
        print("\nERROR: No encodings to save")
        return False

    try:
        with open(ENCODINGS_FILE, "wb") as f:
            pickle.dump(encodings_dict, f)
        print(f"\n✓ Encodings saved successfully to: {ENCODINGS_FILE}")
        return True
    except Exception as e:
        print(f"\nERROR saving encodings: {str(e)}")
        return False


def main():
    print("\nStarting face encoding process...")
    print(f"Dataset directory: {DATASET_DIR}\n")

    encodings_dict = load_face_encodings()

    if not encodings_dict:
        print("\nFailed to generate encodings. Please check your dataset.")
        return

    if save_encodings(encodings_dict):
        print("\n✓ Face encoding process completed successfully!")
        print("You can now run:")
        print("  main.py")
    else:
        print("\n✗ Failed to save encodings.")


if __name__ == "__main__":
    main()
