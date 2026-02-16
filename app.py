import numpy as np
import tensorflow as tf
from flask import Flask, render_template, request, jsonify
from PIL import Image, ImageOps
import io
import base64

app = Flask(__name__)

# Load the trained model
print("Loading model...")
model = tf.keras.models.load_model('emnist_model.h5')

# Mapping for the 47 balanced classes
# Index 0-9 are digits, 10-35 are Upper, 36-46 are Lower
emnist_labels = [
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 
    'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 
    'U', 'V', 'W', 'X', 'Y', 'Z',
    'a', 'b', 'd', 'e', 'f', 'g', 'h', 'n', 'q', 'r', 't'
]

def prepare_image(image_data):
    """
    Decodes the base64 image, converts to grayscale, resizes, 
    and handles the orientation challenge.
    """
    # 1. Decode Base64 string
    header, encoded = image_data.split(",", 1)
    data = base64.b64decode(encoded)
    
    # 2. Open image with PIL
    img = Image.open(io.BytesIO(data))
    
    # 3. Create a white background layer (Canvas sends transparent PNGs often)
    background = Image.new("RGB", img.size, (255, 255, 255))
    background.paste(img, mask=img.split()[3]) # 3 is the alpha channel
    
    # 4. Convert to Grayscale (L) and Invert
    # Model expects white text on black background, but we draw black on white.
    img_gray = ImageOps.invert(background.convert('L'))
    
    # 5. Resize to 28x28
    img_resized = img_gray.resize((28, 28), Image.Resampling.LANCZOS)
    
    # 6. Convert to Numpy Array and Normalize
    img_array = np.array(img_resized) / 255.0
    img_array = img_array.reshape(1, 28, 28, 1)
    
    return img_array

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    image_data = data['image']
    
    # Process image
    processed_image = prepare_image(image_data)
    
    # Predict
    prediction = model.predict(processed_image)
    
    # Get Top 3 probabilities
    top_3_indices = np.argsort(prediction[0])[-3:][::-1]
    
    results = []
    for i in top_3_indices:
        results.append({
            "char": emnist_labels[i],
            "probability": float(prediction[0][i]) * 100
        })
        
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)