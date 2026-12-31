
#install required libraries
#pip install tensorflow matplotlib numpy

import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

# Load MNIST dataset
(x_train, y_train), (x_test, y_test) = (
    tf.keras.datasets.mnist.load_data()
)

# Normalize image pixels
x_train = x_train / 255.0
x_test = x_test / 255.0

# Create Neural Network
model = tf.keras.Sequential([

    tf.keras.layers.Flatten(input_shape=(28, 28)),

    tf.keras.layers.Dense(
        128,
        activation="relu"
    ),

    tf.keras.layers.Dense(
        64,
        activation="relu"
    ),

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

# Train model
print("Training Neural Network...")

model.fit(
    x_train,
    y_train,
    epochs=5,
    validation_split=0.1
)

# Evaluate model
loss, accuracy = model.evaluate(x_test, y_test)

print("\n===== MODEL PERFORMANCE =====")

print("Test Accuracy:", round(accuracy * 100, 2), "%")

# Predict digit
index = 0

image = x_test[index]

prediction = model.predict(
    np.expand_dims(image, axis=0),
    verbose=0
)

predicted_digit = np.argmax(prediction)

print("\nActual Digit:", y_test[index])
print("Predicted Digit:", predicted_digit)

# Display image
plt.imshow(image, cmap="gray")

plt.title(
    "Predicted Digit: " + str(predicted_digit)
)

plt.axis("off")
plt.show()

# Save model
model.save("digit_recognition_model.keras")

print("\nModel saved successfully!")

