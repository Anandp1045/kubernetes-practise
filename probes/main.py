from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/unhealthy")
def unhealthy_check():
    raise HTTPException(status_code=500, detail="Service is unhealthy")