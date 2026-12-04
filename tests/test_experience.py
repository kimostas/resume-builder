def test_create_experience_requires_auth(client):
    r = client.post("/experiences/", json={
        "company": "X", "role": "QA", "start_date": "2023-01-01"
    })
    assert r.status_code == 401


def test_create_experience_success(auth_client):
    r = auth_client.post("/experiences/", json={
        "company": "X", "role": "QA Engineer", "start_date": "2023-01-01", "tracks": "qa"
    })
    assert r.status_code == 201
    data = r.json()
    assert data["company"] == "X"
    assert data["tracks"] == "qa"
    assert "owner_id" in data


def test_invalid_track_returns_422(auth_client):
    r = auth_client.post("/experiences/", json={
        "company": "X", "role": "QA", "start_date": "2023-01-01", "tracks": "dev"
    })
    assert r.status_code == 422


def test_list_only_own_experiences(auth_client, client):
    # auth_client создаёт опыт
    auth_client.post("/experiences/", json={
        "company": "X", "role": "QA", "start_date": "2023-01-01"
    })

    # Второй пользователь
    client.post("/auth/register", json={"email": "other@b.com", "password": "12345678"})
    token = client.post("/auth/login", data={"username": "other@b.com", "password": "12345678"}).json()["access_token"]
    other_headers = {"Authorization": f"Bearer {token}"}

    r = client.get("/experiences/", headers=other_headers)
    assert r.status_code == 200
    assert r.json() == []  # чужой опыт не виден


def test_get_foreign_experience_returns_403(auth_client, client):
    created = auth_client.post("/experiences/", json={
        "company": "X", "role": "QA", "start_date": "2023-01-01"
    }).json()
    exp_id = created["id"]

    client.post("/auth/register", json={"email": "other@b.com", "password": "12345678"})
    token = client.post("/auth/login", data={"username": "other@b.com", "password": "12345678"}).json()["access_token"]

    r = client.get(f"/experiences/{exp_id}", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 403


def test_update_experience_partial(auth_client):
    created = auth_client.post("/experiences/", json={
        "company": "X", "role": "QA", "start_date": "2023-01-01"
    }).json()
    exp_id = created["id"]

    r = auth_client.patch(f"/experiences/{exp_id}", json={"role": "Senior QA"})
    assert r.status_code == 200
    assert r.json()["role"] == "Senior QA"
    assert r.json()["company"] == "X"  # не изменилось


def test_delete_experience(auth_client):
    created = auth_client.post("/experiences/", json={
        "company": "X", "role": "QA", "start_date": "2023-01-01"
    }).json()
    exp_id = created["id"]

    assert auth_client.delete(f"/experiences/{exp_id}").status_code == 204
    assert auth_client.get(f"/experiences/{exp_id}").status_code == 404