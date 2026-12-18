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

def test_user_can_access_own_document():
    response = client.get("/api/documents/102")
    assert response.status_code == 200

def test_user_cannot_access_other_users_doc():
    response = client.get("/api/documents/103")
    assert response.status_code == 403

def test_doc_not_found():
    response = client.get("/api/documents/99999")
    assert response.status_code == 404