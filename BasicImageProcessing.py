GM8.txt
100%
#Basic Image Processing and Transformations using OpenCV
import cv2
import os

# --- FIX START ---
# Ensure 'input.jpg' exists in your Colab environment. You can upload it via the Files tab.

# 1. Read Image
img = cv2.imread('input.jpg')

# Check if image was loaded successfully
if img is None:
    print("Error: Could not load image 'input.jpg'. Please ensure the file exists and is accessible.")
    # Optionally, create a dummy image or exit if no image is crucial for further steps
    # For now, we'll just print an error and stop execution for image processing parts.
else:
    print("Original Image Shape (H, W, Channels):", img.shape)

    # 2. Color Conversion: BGR to Grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. Transformation: Resize to 200x200
    resized = cv2.resize(img, (200, 200))

    # 4. Transformation: Rotate 90 degrees clockwise
    rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # 5. Save the transformed images
    cv2.imwrite('output_gray.jpg', gray)
    cv2.imwrite('output_resized.jpg', resized)
    cv2.imwrite('output_rotated.jpg', rotated)

    print("Images successfully transformed and saved:")
    print("1. output_gray.jpg (Grayscale)")
    print("2. output_resized.jpg (Resized: 200x200)")
    print("3. output_rotated.jpg (Rotated 90 deg)")
# --- FIX END ---