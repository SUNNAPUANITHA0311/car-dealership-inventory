# =========================================================
# UNAUTHENTICATED ACCESS
# =========================================================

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


def test_unauthenticated_user_cannot_get_vehicle(client):
    response = client.get("/api/vehicles/999999")

    assert response.status_code == 401


def test_unauthenticated_user_cannot_update_vehicle(client):
    response = client.put(
        "/api/vehicles/999999",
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


def test_unauthenticated_user_cannot_delete_vehicle(client):
    response = client.delete(
        "/api/vehicles/999999"
    )

    assert response.status_code == 401


# =========================================================
# USER ROLE
# =========================================================

def test_user_role_cannot_create_vehicle(auth_client):
    response = auth_client.post(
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

    assert response.status_code == 403


def test_user_role_cannot_update_vehicle(
    admin_client,
    auth_client,
):
    create_response = admin_client.post(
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

    assert create_response.status_code == 201

    vehicle_id = create_response.json()["id"]

    response = auth_client.put(
        f"/api/vehicles/{vehicle_id}",
        json={
            "make": "Honda",
            "model": "Civic",
            "year": 2025,
            "price": 30000.00,
            "mileage": 5000,
            "color": "Black",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 403


def test_user_role_cannot_delete_vehicle(
    admin_client,
    auth_client,
):
    create_response = admin_client.post(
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

    assert create_response.status_code == 201

    vehicle_id = create_response.json()["id"]

    response = auth_client.delete(
        f"/api/vehicles/{vehicle_id}"
    )

    assert response.status_code == 403


# =========================================================
# DEALER ROLE
# =========================================================

def test_dealer_can_create_vehicle(dealer_client):
    response = dealer_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Corolla",
            "year": 2024,
            "price": 25000.00,
            "mileage": 10000,
            "color": "Blue",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 201


def test_dealer_can_update_vehicle(dealer_client):
    create_response = dealer_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Corolla",
            "year": 2024,
            "price": 25000.00,
            "mileage": 10000,
            "color": "Blue",
            "status": "AVAILABLE",
        },
    )

    assert create_response.status_code == 201

    vehicle_id = create_response.json()["id"]

    response = dealer_client.put(
        f"/api/vehicles/{vehicle_id}",
        json={
            "make": "Honda",
            "model": "Civic",
            "year": 2025,
            "price": 27000.00,
            "mileage": 5000,
            "color": "Red",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 200


def test_dealer_can_delete_vehicle(dealer_client):
    create_response = dealer_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Corolla",
            "year": 2024,
            "price": 25000.00,
            "mileage": 10000,
            "color": "Blue",
            "status": "AVAILABLE",
        },
    )

    assert create_response.status_code == 201

    vehicle_id = create_response.json()["id"]

    response = dealer_client.delete(
        f"/api/vehicles/{vehicle_id}"
    )

    assert response.status_code == 204


# =========================================================
# ADMIN ROLE
# =========================================================

def test_admin_can_create_vehicle(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Ford",
            "model": "Mustang",
            "year": 2024,
            "price": 35000.00,
            "mileage": 8000,
            "color": "Black",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 201


def test_admin_can_update_vehicle(admin_client):
    create_response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Ford",
            "model": "Mustang",
            "year": 2024,
            "price": 35000.00,
            "mileage": 8000,
            "color": "Black",
            "status": "AVAILABLE",
        },
    )

    assert create_response.status_code == 201

    vehicle_id = create_response.json()["id"]

    response = admin_client.put(
        f"/api/vehicles/{vehicle_id}",
        json={
            "make": "Ford",
            "model": "Mustang GT",
            "year": 2025,
            "price": 40000.00,
            "mileage": 3000,
            "color": "Red",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 200


def test_admin_can_delete_vehicle(admin_client):
    create_response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Ford",
            "model": "Mustang",
            "year": 2024,
            "price": 35000.00,
            "mileage": 8000,
            "color": "Black",
            "status": "AVAILABLE",
        },
    )

    assert create_response.status_code == 201

    vehicle_id = create_response.json()["id"]

    response = admin_client.delete(
        f"/api/vehicles/{vehicle_id}"
    )

    assert response.status_code == 204

