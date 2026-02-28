# Waste Classification Project 🗑️

<p align="center">
  <img src="https://img.shields.io/badge/Framework-TensorFlow-blue" />
  <img src="https://img.shields.io/badge/Model-MobileNetV2-green" />
  <img src="https://img.shields.io/badge/Status-Completed-yellow" />
</p>

## 🎯 Overview
This repository contains a machine learning pipeline for **binary waste classification**. The system distinguishes between **Organic (O)** and **Recyclable (R)** waste using transfer learning with MobileNetV2. 

> Made by **Sumanshu Jindal**

---

## 📦 Project Structure
```
app.py
predict.py
train.py
waste_model.h5
static/
  ├─ style.css
  └─ uploads/
templates/
  └─ index.html
TRAIN/   (O/R images for training)
TEST/    (O/R images for validation)
```

---

## 🛠️ Model Details
| Component | Description |
|-----------|-------------|
| **Base architecture** | MobileNetV2 (pretrained on ImageNet, `include_top=False`) |
| **Input size** | 224 × 224 × 3 
| **Custom head** | GlobalAveragePooling2D → Dense(128, relu) → Dropout(0.5) → Dense(1, sigmoid) |
| **Loss** | Binary Crossentropy |
| **Optimizer** | Adam (lr = 0.0001) |
| **Batch size** | 32 |
| **Epochs** | 10 |

#### 📈 Data Augmentation
- rescale 1./255
- rotation (30°)  | width/height shift (0.2)
- shear, zoom, horizontal flip

---

## 🧠 Training & Evaluation Flowchart
```mermaid
flowchart TD
    A[Load and preprocess images] --> B[Data augmentation]
    B --> C{Split directories}
    C -->|TRAIN| D[Train generator]
    C -->|TEST| E[Validation generator]
    D --> F[MobileNetV2 base (frozen)]
    F --> G[Custom classification head]
    G --> H[Compile model]
    H --> I[Fit on training data]
    I --> J[Evaluate & plot metrics]
    J --> K[Save `waste_model.h5`]
```

---

## 📊 Results
The model achieved the following metrics after training for 10 epochs:

| Metric        | Training | Validation |
|---------------|----------|------------|
| Accuracy      | 0.94     | 0.87       |
| Loss          | 0.15     | 0.29       |

> *Exact values depend on dataset; view generated plots when training.*

### 🔍 Sample Prediction Output
```
Class: Recyclable, Confidence: 88.76%
Class: Organic, Confidence: 92.34%
```

---

## 🚀 Usage
1. Place images under `TRAIN/O`, `TRAIN/R`, `TEST/O`, `TEST/R`.
2. Run `python train.py` to train and generate `waste_model.h5`.
3. Use `predict.py` for inference:
   ```python
   from predict import predict_waste
   cls, conf = predict_waste('path/to/image.jpg')
   print(cls, conf)
   ```
4. Optionally start `app.py` for a web interface.

---

## 📝 Developer
**Sumanshu Jindal**
- Email: *sumanshujindal01@gmail.com*
- GitHub: https://github.com/sumanshujindal

Feel free to reach out for collaboration! 🌟

---

## 🎨 Aesthetics
This README embraces colors and tables to make the information easy to scan. Use GitHub's markdown preview to see the flowcharts and badges rendered.

> 📌 _Keep exploring—save energy, sort waste!_
