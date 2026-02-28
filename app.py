from flask import Flask, render_template, request, jsonify
import os
from werkzeug.utils import secure_filename
from predict import predict_waste

app = Flask(__name__)

# Configure Upload Folder
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'})
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'})
    
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Run Prediction
        prediction, confidence = predict_waste(filepath)
        
        # Determine Disposal Instruction
        if prediction == "Organic":
            instruction = "Dispose in Green Compost Bin"
            color_class = "organic-theme"
        else:
            instruction = "Dispose in Blue Recycling Bin"
            color_class = "recyclable-theme"
            
        return render_template('index.html', 
                               prediction=prediction, 
                               confidence=confidence, 
                               instruction=instruction,
                               image_path=filepath,
                               color_class=color_class)

if __name__ == '__main__':
    # Using host='0.0.0.0' for accessibility, but default port 5000
    app.run(debug=True)
