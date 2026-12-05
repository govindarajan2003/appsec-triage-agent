from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app=app)

def test_valid_request():
    response = client.post(
        "/lab/inspect",
        params={"source":"pytest"},
        headers={"x-lab-client":"test-runner"},
        json={
            "message": "hi",
            "count": 5
        }
    )
    assert response.status_code == 200
    assert response.json() == {
        "source": "pytest",
        "client": "test-runner",
        "message": "hi",
        "count": 5
    }

def test_missing_count():
    response = client.post(
        "/lab/inspect",
        params={"source":"pytest"},
        headers={"x-lab-client":"test-runner"},
        json={
            "message": "hi"
        }
    )

    assert response.status_code == 422

def test_negative_count():
    response = client.post(
        "/lab/inspect",
        params={"source":"pytest"},
        headers={"x-lab-client":"test-runner"},
        json={
            "message": "hi",
            "count": -5
        }
    )

    assert response.status_code == 422

def test_no_param_header():
    response = client.post(
        "/lab/inspect",
        json={
            "message": "hi",
            "count": 5
        }
    )

    assert response.status_code == 200
    assert response.json() == {
        "source": "unknown",
        "client": None,
        "message": "hi",
        "count": 5
    }

def test_arbitrary_auth_header_does_not_change_response():
    payload = {"message": "hello", "count": 1}
    
    baseline = client.post(
        "/lab/inspect",
        json=payload,
        params={"source":"pytest"}
    )

    with_fake_credentials = client.post(
        "/lab/inspect",
        headers={
            "Authorization":"Bearer fake-token-demo",
            "Cookie": "Session_id=fake-demo-session"
        },
        params={"source":"pytest"},
        json=payload,
    )
    assert baseline.status_code == 200
    assert with_fake_credentials.status_code == 200
    assert baseline.json() == with_fake_credentials.json()
    
    
    