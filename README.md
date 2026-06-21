# 🐶🐱 Cat vs Dog Classifier

A deep learning web application that classifies images as **Cat** or **Dog** using **PyTorch**, **Transfer Learning**, and **Flask**. Users can upload an image or capture one using a webcam to receive real-time predictions with confidence scores.

---

## 🚀 Features

* Image upload prediction
* Webcam image capture
* Real-time classification
* Confidence score display
* Transfer Learning with ResNet18
* Flask-based web interface
* Modular project architecture

---

## 🛠️ Tech Stack

* Python
* PyTorch
* Torchvision
* Flask
* HTML
* CSS
* JavaScript
* SQL

---

## 📂 Project Structure

```text
DOG_&_CAT/
│
├── database/
│   └── schema.sql
│
├── dataset/
│   ├── train/
│   └── test/
│
├── model/
│   └── cat_dog_model.pth
│
├── routes/
│   ├── home_routes.py
│   ├── predict_routes.py
│   └── camera_routes.py
│
├── services/
│   └── predictor.py
│
├── static/
├── templates/
│
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

---

## 🧠 Model Information

* Architecture: ResNet18
* Framework: PyTorch
* Input Size: 224 × 224
* Classes: Cat, Dog
* Training Method: Transfer Learning

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/cat-dog-classifier.git
cd cat-dog-classifier
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate environment:

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Application

```bash
python app.py
```

Open browser:

```text
http://127.0.0.1:5000
```

---

## 📸 Usage

1. Upload a cat or dog image.
2. Or capture an image using webcam.
3. Click **Predict**.
4. View predicted class and confidence score.

---

## 🎯 Learning Outcomes

* Deep Learning Fundamentals
* Transfer Learning
* Computer Vision
* Flask Web Development
* Image Classification
* Model Deployment
* Project Structuring

---

## 📌 Future Improvements

* Multi-class pet classification
* Mobile responsive UI
* User authentication
* Prediction history
* Cloud deployment using Render

---

## 👨‍💻 Author

**Mohd Suhail**

B.Tech Information Technology
AI/ML Enthusiast | Python Developer | Deep Learning Learner

GitHub: https://github.com/your-github-username
LinkedIn: https://linkedin.com/in/your-linkedin-profile

---

⭐ If you found this project useful, consider giving it a star.
