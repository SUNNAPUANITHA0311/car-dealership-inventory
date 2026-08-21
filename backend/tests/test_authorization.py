def test_unauthenticated_user_cannot_create_vehicle(client):
    response = client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 401


def test_unauthenticated_user_cannot_view_vehicles(client):
    response = client.get("/api/vehicles")

    assert response.status_code == 401


def test_user_role_cannot_create_vehicle(client):
    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "Normal User",
            "email": "authorization_user@example.com",
            "password": "TestPassword123",
        },
    )

    assert register_response.status_code in (200, 201)

    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "authorization_user@example.com",
            "password": "TestPassword123",
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    response = client.post(
        "/api/vehicles",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 403