from fastapi import FastAPI

app = FastAPI(
    title="COXBIT SmartFarm AI API",
    version="0.1.0",
    description="Development API scaffold for the COXBIT SmartFarm AI prototype.",
)

@app.get("/health")
def health_check():
    return {"status": "ok", "project": "COXBIT SmartFarm AI"}
