# Handwritten Character Recognition (EMNIST)

This project is a full-stack Machine Learning application that recognizes handwritten digits and letters. It uses a Convolutional Neural Network (CNN) trained on the EMNIST (Balanced) dataset and provides a Flask-based web interface for real-time drawing and prediction.

## Project Structure

```
emnist_project
├── model/ 
│   ├── model_train.ipynb  # Jupyter Notebook for preprocessing and training
│   └── install_data.py    # Downloads and prepares the EMNIST dataset
├── static/
│   ├── script.js          # Canvas drawing & request logic
│   └── style.css          # UI styling
├── templates/
│   └── index.html         # Web interface
├── Demo.mp4               # Demo Video
├── app.py                 # Flask backend for inference
├── emnist_model.h5        # Trained model
├── readme.md              # Readme File
└── requirements.txt       # For installing requried libraries
```

## Setup and Usage

### 1. Environment Setup

Run pip install -r requirements.txt in your terminal.

```bash
pip install -r requirements.txt
```

### 2. Download the Dataset

Run the dataset installation script to fetch EMNIST from Kaggle and organize the files:

```bash
python install_data.py
```

The dataset will be placed inside the `model/` directory.

### 3. Train the Model (Jupyter Notebook)

Open the training notebook:

```
model_train.ipynb
```

Training details:

* Reads EMNIST CSV files from the `model/` folder
* Applies a transpose operation to fix EMNIST’s default sideways image orientation
* Trains a CNN on the EMNIST Balanced split
* Saves the trained model as:

```python
model.save("emnist_model.h5")
```

Note: The file `emnist_model.h5` must be saved in the project root directory (same level as `app.py`) so the Flask app can load it correctly.

### 4. Run the Web Application

After training is complete, start the Flask server:

```bash
python app.py
```

Open your browser and navigate to:

```
http://127.0.0.1:5000
```

## Model Capabilities

The model is trained on **47 classes** from the EMNIST Balanced dataset:

* Digits: `0–9`
* Uppercase letters: `A–Z`
* Lowercase letters distinct from uppercase:

```
a, b, d, e, f, g, h, n, q, r, t
```

## Demo Video

You can see how model predicting by watching 
```
Demo.mp4
```


## Tips for Best Accuracy

* **Single Character Only**
  The model is designed to classify **one character at a time**. Drawing multiple characters (e.g. `11`, `AB`) will be interpreted as a single shape and may produce incorrect predictions.

* **Center Your Drawing**
  Draw the character large and centered on the canvas.

* **Clear Strokes**
  Avoid very thin or very small strokes for better recognition results.

## Possible Future Improvements

* Multi-character segmentation and recognition
* TensorFlow Lite export for edge deployment
* Accuracy comparison across EMNIST splits
* Mobile-friendly UI

## License

This project is intended for educational and research purposes.
Please review the EMNIST dataset license before using it in production.
