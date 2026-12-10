# ML-Iris

A local Iris species classifier built for the SAP program’s Module 1 on MLOps and containerization. A scikit-learn logistic regression model predicts the species from four flower measurements in centimetres. FastAPI serves predictions, and a browser form displays the result.

## Run locally

The training notebook used Python 3.14.4. Run these commands in PowerShell from a fresh checkout:

```powershell
git clone https://github.com/MAKx-code/ML-Iris.git
cd ML-Iris
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m uvicorn app:app --reload
```

Leave the API running. In a second terminal, from the same project folder, run:

```powershell
.\venv\Scripts\python.exe -m http.server 5500 --bind 127.0.0.1 --directory frontend
```

Open [Iris Lab](http://127.0.0.1:5500/) and select **Setosa**, then **Predict species**. The sample should display **Iris setosa · Class 0**. The API allows requests from `http://127.0.0.1:5500`.

## Test the API

Open [Swagger UI](http://127.0.0.1:8000/docs), expand **POST /predict**, and select **Try it out**. Send a JSON array containing sepal length, sepal width, petal length, and petal width, in that order:

```json
[5.1, 3.5, 1.4, 0.2]
```

Expected response:

```json
{"prediction": 0}
```

| Class ID | Species |
| --- | --- |
| 0 | Iris setosa |
| 1 | Iris versicolor |
| 2 | Iris virginica |

## Project files

| File | Purpose |
| --- | --- |
| `Iris.csv` | Labeled flower measurements used for training |
| `train_iris.ipynb` | Feature selection, training, evaluation, and model export |
| `my_model.joblib` | Fitted model loaded when FastAPI starts |
| `app.py` | Prediction endpoint and local frontend access settings |
| `frontend/index.html` | Browser form and prediction display |
| `requirements.txt` | Python dependencies |

## Retrain the model

The checked-in model is ready to load when the API starts. To retrain, open `train_iris.ipynb` in VS Code or Jupyter with the project environment selected. In a fresh clone, change the CSV path to `Iris.csv`, keep the export to the relative path `my_model.joblib`, and skip the later export cells that use an absolute Windows path. Run the training and evaluation cells from the project directory, then restart Uvicorn to load the exported model.

The notebook uses the four measurement columns as inputs and `Species` as the target. During prediction, FastAPI uses the saved model directly.
