from fastapi import FastAPI


app = FastAPI(title="Project KALI")


@app.get("/health")
def health():
    """Return the health status of Project KALI."""
    return {"status": "healthy", "service": "Project KALI"}