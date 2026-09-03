from fastapi import FastAPI

app = FastAPI(title="Epoch")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
