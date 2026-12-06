
import tensorflow as tf
import json
import os

# Dataset location
DATASET_PATH = r"C:\Users\RAKESH KUMAR\Downloads\PlantVillage-Dataset-master\PlantVillage-Dataset-master\raw\color"

# Image settings
IMAGE_SIZE = (128, 128)
BATCH_SIZE = 32

print("Loading PlantVillage dataset...")

# Load training images
train_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="training",
    seed=123,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE
)

# Load validation images
validation_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="validation",
    seed=123,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE
)

# Save category names
class_names = train_data.class_names

with open("class_names.json", "w") as file:
    json.dump(class_names, file)

print("Number of categories:", len(class_names))

# Improve data loading
AUTOTUNE = tf.data.AUTOTUNE

train_data = train_data.prefetch(buffer_size=AUTOTUNE)
validation_data = validation_data.prefetch(buffer_size=AUTOTUNE)

# Build AI model
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(128, 128, 3)),
    tf.keras.layers.Rescaling(1.0 / 255),

    tf.keras.layers.Conv2D(32, 3, activation="relu"),
    tf.keras.layers.MaxPooling2D(),

    tf.keras.layers.Conv2D(64, 3, activation="relu"),
    tf.keras.layers.MaxPooling2D(),

    tf.keras.layers.Conv2D(128, 3, activation="relu"),
    tf.keras.layers.MaxPooling2D(),

    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dropout(0.5),
    tf.keras.layers.Dense(len(class_names), activation="softmax")
])

# Compile model
model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# Train model
print("Starting AI model training...")

model.fit(
    train_data,
    validation_data=validation_data,
    epochs=3
)

# Save trained model
model.save("plant_disease_model.keras")

print("Training completed successfully!")
print("Model saved as plant_disease_model.keras")
