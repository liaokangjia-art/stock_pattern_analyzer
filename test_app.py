import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_stock_endpoint(client):
    """Test that the stock endpoint returns a 200 OK and valid JSON."""
    response = client.get('/stock?ticker=MSFT')
    assert response.status_code == 200
    data = response.get_json()
    assert data['ticker'] == 'MSFT'
    assert 'price' in data
