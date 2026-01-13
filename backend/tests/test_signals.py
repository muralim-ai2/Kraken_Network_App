def test_create_signal(client):
    response = client.post(
        "/api/signals/",
        json={"content": "Testing signal creation"},
        headers={"X-Mock-User-Id": "1"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["content"] == "Testing signal creation"
    assert "id" in data
    assert "momentum" in data

def test_get_signal_feed(client):
    # Create a signal first
    client.post(
        "/api/signals/",
        json={"content": "Feed test signal"},
        headers={"X-Mock-User-Id": "1"}
    )
    
    response = client.get(
        "/api/signals/feed",
        headers={"X-Mock-User-Id": "2"}
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert data[0]["content"] == "Feed test signal"

def test_momentum_detection(client):
    # Test 'launching' momentum
    response = client.post(
        "/api/signals/",
        json={"content": "Launching a new product today!"},
        headers={"X-Mock-User-Id": "1"}
    )
    assert response.status_code == 200
    assert response.json()["momentum"] == "launching"

    # Test 'exploring' momentum
    response = client.post(
        "/api/signals/",
        json={"content": "Exploring new ideas for a startup."},
        headers={"X-Mock-User-Id": "1"}
    )
    assert response.status_code == 200
    assert response.json()["momentum"] == "exploring"
