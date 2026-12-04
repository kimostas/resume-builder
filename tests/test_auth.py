def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_register_success(client):
    r = client.post("/auth/register", json={"email": "a@b.com", "password": "12345678"})
    assert r.status_code == 201
    data = r.json()
    assert data["email"] == "a@b.com"
    assert "id" in data
    assert "hashed_password" not in data


def test_register_duplicate_email_returns_409(client):
    payload = {"email": "dup@b.com", "password": "12345678"}
    assert client.post("/auth/register", json=payload).status_code == 201
    assert client.post("/auth/register", json=payload).status_code == 409


def test_register_short_password_returns_422(client):
    r = client.post("/auth/register", json={"email": "a@b.com", "password": "short"})
    assert r.status_code == 422


def test_login_wrong_password_returns_401(client):
    client.post("/auth/register", json={"email": "a@b.com", "password": "12345678"})
    r = client.post("/auth/login", data={"username": "a@b.com", "password": "wrong"})
    assert r.status_code == 401


def test_me_without_token_returns_401(client):
    assert client.get("/auth/me").status_code == 401


def test_me_with_token_returns_user(auth_client):
    r = auth_client.get("/auth/me")
    assert r.status_code == 200
    assert r.json()["email"] == "test@example.com"