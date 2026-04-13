from fastapi import FastAPI, Query
import pickle
import os

app = FastAPI(title="Wine Quality Prediction API")

# Load model
model = None
if os.path.exists('outputs/model.pkl'):
    with open('outputs/model.pkl', 'rb') as f:
        model = pickle.load(f)

@app.get("/")
def root():
    return {"message": "Wine Quality Prediction API"}

@app.get("/predict")
def predict(
    fixed_acidity: float = Query(...),
    volatile_acidity: float = Query(...),
    citric_acid: float = Query(...),
    residual_sugar: float = Query(...),
    chlorides: float = Query(...),
    free_sulfur_dioxide: float = Query(...),
    total_sulfur_dioxide: float = Query(...),
    density: float = Query(...),
    pH: float = Query(...),
    sulphates: float = Query(...),
    alcohol: float = Query(...)
):
    if model is None:
        return {"error": "Model not loaded. Train the model first."}
    
    features = [[
        fixed_acidity, volatile_acidity, citric_acid, residual_sugar,
        chlorides, free_sulfur_dioxide, total_sulfur_dioxide,
        density, pH, sulphates, alcohol
    ]]
    
    prediction = model.predict(features)[0]
    return {"wine_quality": int(prediction)}

@app.get("/health")
def health():
    return {"status": "healthy"}
