from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_anomaly_endpoint():

    response = client.get("/anomalies")

    assert response.status_code == 200