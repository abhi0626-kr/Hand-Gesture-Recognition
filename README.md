# Hand Gesture Recognition using Deep Learning

A Convolutional Neural Network (CNN) model for recognizing hand gestures. Built with Keras/TensorFlow, this project classifies hand gestures into 6 categories.

## Gesture Classes

| ID | Gesture | Description |
|----|---------|-------------|
| 0  | FIVE    | Open hand with all 5 fingers extended |
| 1  | FOUR    | Four fingers up |
| 2  | LIKE    | Thumbs up gesture |
| 3  | NONE    | Closed fist |
| 4  | OK      | OK sign (thumb and index finger circle) |
| 5  | PEACE   | Peace/Victory sign (V shape) |

## Project Structure

```
Hand Gesture recognition/
├── main.py                 # Training script - builds and trains the CNN model
├── Test.py                 # Testing script - loads model and classifies images
├── model.h5               # Trained model weights
├── model.json             # Model architecture
└── gesture_samples/       # Training/testing image dataset
    ├── FIVE/
    ├── FOUR/
    ├── LIKE/
    ├── NONE/
    ├── OK/
    ├── PEACE/
    ├── generate_samples.py    # Script to create placeholder images
    ├── download_dataset.py    # Script to download real hand images from Kaggle
    └── README.md             # Dataset documentation
```

## Model Architecture

- **Conv2D layers**: 5 convolutional layers with MaxPooling and BatchNormalization
- **Filters**: 32 → 64 → 64 → 96 → 32
- **Dropout**: 0.2 and 0.3 for regularization
- **Dense layers**: 128 neurons + 6 output classes (softmax)
- **Optimizer**: Adam
- **Loss**: Categorical Crossentropy

## Prerequisites

### Python Environment
- Python 3.7+
- TensorFlow/Keras
- OpenCV (cv2)
- NumPy
- Pillow
- SciPy

### Install Dependencies

```bash
pip install tensorflow keras opencv-python numpy pillow scipy
```

Or for the virtual environment:
```bash
"C:/Users/hp/OneDrive/Desktop/vs code/python/.venv/Scripts/python.exe" -m pip install tensorflow keras opencv-python numpy pillow scipy
```

## Setup

### 1. Prepare Dataset

**Option A: Use Real Hand Gesture Images (Recommended)**

Download a real hand gesture dataset from Kaggle:
```bash
cd gesture_samples
python download_dataset.py
```

This downloads the ASL Alphabet dataset and organizes images into the gesture folders.

**Option B: Generate Placeholder Images (Testing Only)**

```bash
cd gesture_samples
python generate_samples.py
```

Creates simple visual placeholders for quick testing (not suitable for production).

**Option C: Manual Dataset**

Add your own hand gesture photos to the respective folders in `gesture_samples/`:
- Place images in folders: `FIVE/`, `FOUR/`, `LIKE/`, `NONE/`, `OK/`, `PEACE/`
- Recommended: 100+ images per class for better accuracy
- Images will be automatically resized to 128×128 during training

### 2. Train the Model

Run the training script:

```bash
python main.py
```

Or with virtual environment:
```bash
cd "C:\Users\hp\OneDrive\Desktop\vs code\python\AI master\Deep learnig\Hand Gesture recognition"
python main.py
```

**Training Parameters:**
- Epochs: 5
- Batch size: 32
- Target image size: 128×128
- Data augmentation: shear, zoom, horizontal flip

**Output:**
- `model.json` - Model architecture
- `model.h5` - Trained weights

### 3. Test the Model

Run the test script to classify images:

```bash
python Test.py
```

The script will:
1. Load the trained model
2. Scan the `test/` folder (or `gesture_samples/` by default)
3. Classify each image
4. Print predicted gesture labels

## Usage

### Training from Scratch

```python
# Run main.py
python main.py
```

### Testing/Inference

```python
# Run Test.py
python Test.py
```

### Custom Prediction

```python
from keras.preprocessing import image
from keras.models import model_from_json
import numpy as np

# Load model
json_file = open('model.json', 'r')
loaded_model_json = json_file.read()
json_file.close()
model = model_from_json(loaded_model_json)
model.load_weights("model.h5")

# Predict single image
img = image.load_img('path/to/image.jpg', target_size=(128, 128))
img_array = image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)
img_array = img_array / 255.0  # Normalize

prediction = model.predict(img_array)
classes = {0: 'FIVE', 1: 'FOUR', 2: 'LIKE', 3: 'NONE', 4: 'OK', 5: 'PEACE'}
result = classes[prediction.argmax()]
print(f"Predicted: {result}")
```

## Training Results

With the current small dataset (30 images):
- Training Accuracy: ~57%
- Validation Accuracy: ~47%

**To improve accuracy:**
- Add more training images (500-1000+ per class recommended)
- Train for more epochs (20-50 epochs)
- Use data augmentation
- Fine-tune hyperparameters

## Troubleshooting

### ImportError: Image transformations require SciPy

```bash
pip install --upgrade scipy
```

### FileNotFoundError: 'train' directory not found

The script expects images in `gesture_samples/` folder. Make sure:
- Folders exist: `gesture_samples/FIVE/`, `FOUR/`, etc.
- Each folder contains at least a few images

### Low Accuracy

- Add more diverse training images
- Ensure images are clear and properly labeled
- Increase training epochs
- Use a real hand gesture dataset (not placeholder images)

## Future Improvements

- [ ] Real-time webcam gesture recognition
- [ ] Mobile deployment (TensorFlow Lite)
- [ ] More gesture classes
- [ ] Transfer learning with pre-trained models
- [ ] Improved data augmentation strategies
- [ ] Model quantization for faster inference

## Dataset Sources

**Recommended Datasets:**
1. **ASL Alphabet** - https://www.kaggle.com/datasets/grassknoted/asl-alphabet
2. **LeapGestureDB** - https://www.kaggle.com/datasets/gti-upm/leapgesturedb
3. **Hand Gesture Dataset** - https://github.com/topics/hand-gesture-dataset

## License

Free to use for educational and research purposes.

## Notes

- Ensure consistent lighting and hand positioning for better accuracy
- Images are automatically normalized (pixel values 0-1)
- Model uses categorical crossentropy for multi-class classification
- Batch normalization helps with training stability
