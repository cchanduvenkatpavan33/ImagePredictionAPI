#  Image Prediction API

A REST API built with **FastAPI** and **PyTorch** that predicts the class of an uploaded image using the pre-trained **ResNet18** deep learning model.

---

##  Features

- Upload an image through a REST API
- Predict image class using ResNet18
- Returns prediction in JSON format
- Interactive API documentation with Swagger UI
- Fast and lightweight API using FastAPI

---

##  Tech Stack

- Python 3.11
- FastAPI
- PyTorch
- TorchVision
- Pillow
- Uvicorn

---

##  Project Structure

```
Image-Prediction-API/
│
├── model/
│   └── predictor.py
│
├── uploads/
│
├── main.py
├── labels.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

##  Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Image-Prediction-API.git
cd Image-Prediction-API
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate it

**Windows**

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

##  Run the API

```bash
uvicorn main:app --reload
```

The server will start at

```
http://127.0.0.1:8000
```

---

##  Swagger Documentation

Open your browser and visit

```
http://127.0.0.1:8000/docs
```

You can upload an image directly from Swagger UI.

---

##  API Endpoint

### POST `/predict`

Upload an image and receive its predicted class.

---

##  Example Response

```json
{
    "filename": "cat.jpg",
    "prediction": "tabby"
}
```

---

##  Model

This project uses the **pre-trained ResNet18** model from TorchVision trained on the **ImageNet-1K** dataset.

---

##  Future Improvements

- Confidence score
- Top-5 predictions
- Batch image prediction
- Docker support
- Cloud deployment
- Custom-trained models

---

## Author

**Chandu Venkata Pavan**

GitHub:
https://github.com/cchanduvenkatpavan33

LinkedIn:
(Add your LinkedIn URL here)

---

## Star If you like this project

Give this repository a star on GitHub.
