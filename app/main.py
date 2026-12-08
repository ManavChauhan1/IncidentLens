from fastapi import FastAPI  # type: ignore[import-not-found]

app = FastAPI(
    title="IncidentLens",
    description="AI-powered support and ticket analysis platform",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "application": "IncidentLens",
        "status": "running",
        "version": "0.1.0"
    }

@app.get("/name")
def home():
    return {
        "application": "Name Page",
    }