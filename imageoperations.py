
from PIL import Image

# Read the image
image = Image.open("sample.jpg")

# Display the original image
print("Original Image")
image.show()

# Display image information
print("Image Format :", image.format)
print("Image Size   :", image.size)
print("Image Mode   :", image.mode)

# Resize
resized = image.resize((300, 200))
resized.save("resized.jpg")
resized.show()

# Rotate
rotated = image.rotate(90)
rotated.save("rotated.jpg")
rotated.show()

# Convert to grayscale
gray = image.convert("L")
gray.save("grayscale.jpg")
gray.show()

# Flip horizontally
flipped = image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
flipped.save("flipped.jpg")
flipped.show()

# Crop the image
cropped = image.crop((50, 50, 300, 250))
cropped.save("cropped.jpg")
cropped.show()

print("\nAll image operations completed successfully.")