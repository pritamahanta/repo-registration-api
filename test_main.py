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

    data = response.json()

    assert data["owner"] == "pritamahanta"
    assert data["name"] == "codetrail"
    assert data["id"] in repos


def test_get_all_repos():

    repos.clear()

    client.post(
        "/repo/create",
        json={"url": "https://github.com/pritamahanta/codetrail"}
    )

    response = client.get("/repo/get")

    assert response.status_code == 200 
    assert len(response.json()) == 1
    assert response.json()[0]["owner"] == "pritamahanta"
    assert response.json()[0]["name"] == "codetrail"


def test_get_by_id():

    repos.clear()

    created = client.post(
        "/repo/create",
        json = {"url" : "https://github.com/pritamahanta/codetrail"}
    )

    repo_id = created.json()["id"] 

    response = client.get(f"/repo/get/{repo_id}")

    assert response.json()["id"] == repo_id
    assert response.status_code == 200
    assert response.json()["owner"] == "pritamahanta"
    assert response.json()["name"] == "codetrail"


def test_invalid_url():

    repos.clear()

    response = client.post(
        "/repo/create",
        json = {"url": "https://youtube.com/pritamahanta/codetrail"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid url"
    assert len(repos) == 0


def test_duplicate_repo():

    repos.clear()

    first_response = client.post(
        "/repo/create",
        json = {"url" : "https://github.com/pritamahanta/codetrail"}
    )

    second_response = client.post(
        "/repo/create",
        json = {"url" : "https://github.com/pritamahanta/codetrail/"}
    )


    assert first_response.status_code == 201
    assert len(repos) == 1
    assert first_response.json()["id"] == second_response.json()["id"]
    assert second_response.status_code == 200
    assert first_response.json()["name"] == second_response.json()["name"]
    assert first_response.json()["owner"] == second_response.json()["owner"]



def test_repo_not_found():
    repos.clear()

    response = client.get("/repo/get/nonexistent-id")

    assert response.status_code == 404
    assert response.json()["detail"] == "Repository not found"