from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="AgriMap Mock API", version="0.1")

# Libera acesso do frontend (Vercel, localhost, etc.)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "API mock do AgriMap está rodando!"}

@app.get("/ndvi")
def get_ndvi():
    with open("data/ndvi_mock.json") as f:
        return json.load(f)

@app.get("/weather")
def get_weather():
    with open("data/weather_mock.json") as f:
        return json.load(f)

@app.get("/alerts")
def get_alerts():
    with open("data/alerts_mock.json") as f:
        return json.load(f)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
