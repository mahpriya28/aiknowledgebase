from fastapi.testclient import TestClient
from main import app
from routers.documents import get_current_user

def override_get_current_user():
    class User:
        id = 1
        username = "testuser"
    return User()

dependencies_overrides[get_current_user] = override_get_current_user

client = TestClient(app)

def test_document_not_found():
    response = client.get("/api/documents/99999")
    assert response.status_code == 404

def test_get_profile():
    response = client.get("/api/users/me")
    assert response.status_code == 200

dependencies_overrides = {}