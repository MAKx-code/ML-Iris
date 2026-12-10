from fastapi.middleware.cors import CORSMiddleware
import joblib
from fastapi import FastAPI


model = joblib.load("my_model.joblib")
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)

@app.post("/predict")
def predict(features: list[float]):
    species = model.predict([features])[0]

    class_ids = {
        "Iris-setosa": 0,
        "Iris-versicolor": 1,
        "Iris-virginica": 2,
    }

    return {"prediction": class_ids[species]}

