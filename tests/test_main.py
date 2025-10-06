from fastapi.testclient import TestClient
import os, sys
main_py_dir = os.path.abspath(os.path.dirname('main.py'))
sys.path.append(main_py_dir)


from main import app

client = TestClient(app)

def test_list_models_empty():
    response = client.get("/models")
    assert response.status_code == 200
    assert response.json() == []

def test_register_model():
    payload = {
        "name": "test-model",
        "version": "1.0.0"
    }
    response = client.post("/models", json=payload)
    assert response.status_code == 200
    data = response.json()

    assert data["name"] == payload["name"]
    assert data["version"] == payload["version"]
    assert "id" in data
    assert "created_at" in data

    # Check the model appears in list
    list_response = client.get("/models")
    models = list_response.json()
    assert any(m["id"] == data["id"] for m in models)