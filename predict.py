import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os

def predict_waste(img_path, model_path='waste_model.h5'):
    """
    Loads a saved model and predicts whether an image is Organic or Recyclable.
    """
    # Check if model exists
    if not os.path.exists(model_path):
        return "Model file not found. Please train the model first.", 0.0

    # Load Model
    model = tf.keras.models.load_model(model_path)

    # Preprocess Image
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0

    # Make Prediction
    prediction = model.predict(img_array)[0][0]

    # MobileNetV2 with class_mode='binary' 
    # Usually: 0 -> O (Organic), 1 -> R (Recyclable)
    # Double check mapping if needed, but standard is alphabetical index.
    
    if prediction < 0.5:
        predicted_class = "Organic"
        confidence = (1 - prediction) * 100
    else:
        predicted_class = "Recyclable"
        confidence = prediction * 100

    return predicted_class, round(float(confidence), 2)

if __name__ == "__main__":
    # Example usage (test with an image if available)
    # result, conf = predict_waste('test_image.jpg')
    # print(f"Class: {result}, Confidence: {conf}%")
    pass
