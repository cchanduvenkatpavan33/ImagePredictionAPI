from fastapi import FastAPI, UploadFile, File
import shutil
import os

from model.predictor import predict_image

app = FastAPI(
    title="Image Prediction API",
    description="Image Classification using PyTorch ResNet18",
    version="1.0"
)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Image Prediction API is running!"
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    prediction = predict_image(file_path)

    return {
        "filename": file.filename,
        "prediction": prediction
    }