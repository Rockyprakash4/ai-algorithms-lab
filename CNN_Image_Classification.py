
# pip install tensorflow matplotlib numpy

import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

# Load CIFAR-10 dataset
(x_train, y_train), (x_test, y_test) = (
    tf.keras.datasets.cifar10.load_data()
)

# Define image categories
categories = [
    "Airplane", "Automobile", "Bird",
    "Cat", "Deer", "Dog",
    "Frog", "Horse", "Ship", "Truck"
]

# Normalize image pixels
x_train = x_train / 255.0
x_test = x_test / 255.0

# Create CNN model
model = tf.keras.Sequential([

    # First convolution layer
    tf.keras.layers.Conv2D(
        32,
        (3, 3),
        activation="relu",
        input_shape=(32, 32, 3)
    ),

    tf.keras.layers.MaxPooling2D((2, 2)),

    # Second convolution layer
    tf.keras.layers.Conv2D(
        64,
        (3, 3),
        activation="relu"
    ),

    tf.keras.layers.MaxPooling2D((2, 2)),

    # Convert features into one dimension
    tf.keras.layers.Flatten(),

    # Fully connected layer
    tf.keras.layers.Dense(
        128,
        activation="relu"
    ),

    # Output layer
    tf.keras.layers.Dense(
        10,
        activation="softmax"
    )
])

# Compile model
model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# Display model architecture
model.summary()

# Train model
print("\nTraining CNN Model...")

model.fit(
    x_train,
    y_train,
    epochs=5,
    batch_size=64,
    validation_split=0.1
)

# Evaluate model
loss, accuracy = model.evaluate(
    x_test,
    y_test
)

print("\n===== MODEL PERFORMANCE =====")
print("Test Accuracy:", round(accuracy * 100, 2), "%")

# Predict an image
index = 10

image = x_test[index]

prediction = model.predict(
    np.expand_dims(image, axis=0),
    verbose=0
)

predicted_class = np.argmax(prediction)

actual_class = int(y_test[index][0])

print("\nActual Image:", categories[actual_class])
print("Predicted Image:", categories[predicted_class])

# Display image
plt.imshow(image)

plt.title(
    "Prediction: " + categories[predicted_class]
)

plt.axis("off")
plt.show()

# Save model
model.save("cnn_image_model.keras")

print("\nCNN Model Saved Successfully!")

