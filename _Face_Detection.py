
#install opencv-python

import cv2

# Load face detection model
face_cascade = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

# Load input image
image = cv2.imread("people.jpg")

# Check image
if image is None:
    print("Error: Image not found!")
    exit()



gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)

# Detect faces
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30, 30)
)

# Draw rectangles around detected faces
for (x, y, w, h) in faces:

    cv2.rectangle(
        image,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )




print("===== FACE DETECTION SYSTEM =====")

print("Total Faces Detected:", len(faces))

cv2.imshow("Face Detection", image)

cv2.waitKey(0)
cv2.destroyAllWindows()
