
import tensorflow as tf
import numpy as np
import json
from PIL import Image

# Load trained AI model
model = tf.keras.models.load_model("plant_disease_model.keras")

# Load disease category names
with open("class_names.json", "r") as file:
    class_names = json.load(file)


def predict_disease(image):

    # Resize image
    image = image.resize((128, 128))

    # Convert image into array
    image_array = np.array(image)

    # Prepare image for AI model
    image_array = np.expand_dims(image_array, axis=0)

    # Predict disease
    predictions = model.predict(image_array, verbose=0)

    # Find highest prediction
    predicted_index = np.argmax(predictions[0])

    disease_name = class_names[predicted_index]

    confidence = float(predictions[0][predicted_index]) * 100

    return disease_name, confidence
