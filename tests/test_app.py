from app.main import app


def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["application"] == "Platform Kuis Kampus"


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_submit_quiz_success():
    client = app.test_client()
    response = client.post(
        "/api/quiz",
        json={"answer": "A"}
    )
    assert response.status_code == 200


def test_submit_quiz_missing_answer():
    client = app.test_client()
    response = client.post(
        "/api/quiz",
        json={}
    )
    assert response.status_code == 422


def test_submit_quiz_empty_answer():
    client = app.test_client()
    response = client.post(
        "/api/quiz",
        json={"answer": ""}
    )
    assert response.status_code == 422
