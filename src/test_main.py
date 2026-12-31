from fastapi.testclient import TestClient
from src.main import app


def test_endpoints():
    with TestClient(app) as client:
        res = client.get("/")
        assert res.status_code == 200
        assert res.json() == {"message": "Hello World"}
