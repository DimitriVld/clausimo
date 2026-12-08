from fastapi import FastAPI

app = FastAPI(title="Clausimo")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}