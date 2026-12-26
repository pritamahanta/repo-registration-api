from fastapi.testclient import TestClient
from main import app, repos

client = TestClient(app)


def test_health():
    repos.clear()
    response = client.get("/health")

    assert response.status_code == 200 
    assert response.json() == {"message" : "ok"}


def test_create_repo():

    repos.clear()

    response = client.post(
        "/repo/create",
        json={"url": "https://github.com/pritamahanta/codetrail"}
        )

    assert response.status_code == 201 

    data = response.json

    assert data["owner"] == "pritamahanta"
    assert data["name"] == "codetrail"
    assert data["id"] in repos
