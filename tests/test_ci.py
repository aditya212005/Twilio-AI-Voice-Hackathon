
from fastapi import FastAPI


def test_fastapi_app_creation():
    app = FastAPI(title="Project KALI")

    assert app.title == "Project KALI"
