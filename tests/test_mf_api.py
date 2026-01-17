import pytest
from utils.api_client import APIClient

@pytest.fixture(scope="module")
def api_client():
    return APIClient()

def test_search(api_client):
    response = api_client.get("mf/search?q=HDFC")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_list(api_client):
    response = api_client.get("mf?limit=10&offset=0")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_nav_history(api_client):
    scheme_code = 125497
    response = api_client.get(f"mf/{scheme_code}?startDate=2023-01-01&endDate=2023-12-31")
    assert response.status_code == 200
    assert "data" in response.json()

def test_latest_nav(api_client):
    scheme_code = 125497
    response = api_client.get(f"mf/{scheme_code}/latest")
    assert response.status_code == 200
    assert response.json()["status"] == "SUCCESS"
