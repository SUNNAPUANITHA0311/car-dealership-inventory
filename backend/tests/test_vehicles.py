# =========================================================
# VEHICLE TESTS
# =========================================================


# =========================================================
# CREATE VEHICLE
# =========================================================

def test_create_vehicle(admin_client):
    response = admin_client.post(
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

    assert response.status_code == 201

    data = response.json()

    assert data["make"] == "Toyota"
    assert data["model"] == "Camry"
    assert data["year"] == 2024
    assert data["mileage"] == 12000
    assert data["color"] == "White"
    assert data["status"] == "AVAILABLE"
    assert "id" in data
    assert "created_at" in data


# =========================================================
# GET ALL VEHICLES
# =========================================================

def test_get_vehicles(auth_client, admin_client):
    create_response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Honda",
            "model": "Civic",
            "year": 2023,
            "price": 25000.00,
            "mileage": 15000,
            "color": "Black",
            "status": "AVAILABLE",
        },
    )

    assert create_response.status_code == 201

    response = auth_client.get("/api/vehicles")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) >= 1

    vehicles = [
        vehicle
        for vehicle in data
        if vehicle["make"] == "Honda"
        and vehicle["model"] == "Civic"
    ]

    assert len(vehicles) >= 1


# =========================================================
# GET VEHICLE BY ID
# =========================================================

def test_get_vehicle_by_id(admin_client, auth_client):
    create_response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Corolla",
            "year": 2024,
            "price": 22000.00,
            "mileage": 10000,
            "color": "Blue",
            "status": "AVAILABLE",
        },
    )

    assert create_response.status_code == 201

    vehicle_id = create_response.json()["id"]

    response = auth_client.get(
        f"/api/vehicles/{vehicle_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == vehicle_id
    assert data["make"] == "Toyota"
    assert data["model"] == "Corolla"


# =========================================================
# GET VEHICLE BY ID - NOT FOUND
# =========================================================

def test_get_vehicle_by_id_not_found(auth_client):
    response = auth_client.get(
        "/api/vehicles/999999"
    )

    assert response.status_code == 404


# =========================================================
# UPDATE VEHICLE
# =========================================================

def test_update_vehicle(admin_client):
    create_response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Corolla",
            "year": 2024,
            "price": 22000.00,
            "mileage": 10000,
            "color": "Blue",
            "status": "AVAILABLE",
        },
    )

    assert create_response.status_code == 201

    vehicle_id = create_response.json()["id"]

    response = admin_client.put(
        f"/api/vehicles/{vehicle_id}",
        json={
            "make": "Toyota",
            "model": "Corolla",
            "year": 2025,
            "price": 24000.00,
            "mileage": 5000,
            "color": "Red",
            "status": "SOLD",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == vehicle_id
    assert data["make"] == "Toyota"
    assert data["model"] == "Corolla"
    assert data["year"] == 2025
    assert float(data["price"]) == 24000.00
    assert data["mileage"] == 5000
    assert data["color"] == "Red"
    assert data["status"] == "SOLD"


# =========================================================
# UPDATE VEHICLE - NOT FOUND
# =========================================================

def test_update_vehicle_not_found(admin_client):
    response = admin_client.put(
        "/api/vehicles/999999",
        json={
            "make": "Toyota",
            "model": "Corolla",
            "year": 2025,
            "price": 24000.00,
            "mileage": 5000,
            "color": "Red",
            "status": "SOLD",
        },
    )

    assert response.status_code == 404


# =========================================================
# DELETE VEHICLE
# =========================================================

def test_delete_vehicle(admin_client, auth_client):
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

    get_response = auth_client.get(
        f"/api/vehicles/{vehicle_id}"
    )

    assert get_response.status_code == 404


# =========================================================
# DELETE VEHICLE - NOT FOUND
# =========================================================

def test_delete_vehicle_not_found(admin_client):
    response = admin_client.delete(
        "/api/vehicles/999999"
    )

    assert response.status_code == 404


# =========================================================
# FILTER BY MAKE
# =========================================================

def test_get_vehicles_filter_by_make(
    admin_client,
    auth_client,
):
    admin_client.post(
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

    admin_client.post(
        "/api/vehicles",
        json={
            "make": "Honda",
            "model": "Civic",
            "year": 2023,
            "price": 25000.00,
            "mileage": 15000,
            "color": "Black",
            "status": "AVAILABLE",
        },
    )

    response = auth_client.get(
        "/api/vehicles?make=Toyota"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 1
    assert all(
        vehicle["make"] == "Toyota"
        for vehicle in data
    )


# =========================================================
# FILTER BY PRICE
# =========================================================

def test_get_vehicles_filter_by_price(
    admin_client,
    auth_client,
):
    admin_client.post(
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

    admin_client.post(
        "/api/vehicles",
        json={
            "make": "Honda",
            "model": "Civic",
            "year": 2023,
            "price": 18000.00,
            "mileage": 15000,
            "color": "Black",
            "status": "AVAILABLE",
        },
    )

    response = auth_client.get(
        "/api/vehicles?min_price=20000&max_price=30000"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 1

    assert all(
        20000 <= float(vehicle["price"]) <= 30000
        for vehicle in data
    )


# =========================================================
# FILTER BY STATUS
# =========================================================

def test_get_vehicles_filter_by_status(
    admin_client,
    auth_client,
):
    admin_client.post(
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

    admin_client.post(
        "/api/vehicles",
        json={
            "make": "Honda",
            "model": "Civic",
            "year": 2023,
            "price": 25000.00,
            "mileage": 15000,
            "color": "Black",
            "status": "SOLD",
        },
    )

    response = auth_client.get(
        "/api/vehicles?status=AVAILABLE"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 1
    assert all(
        vehicle["status"] == "AVAILABLE"
        for vehicle in data
    )


# =========================================================
# FILTER BY YEAR
# =========================================================

def test_get_vehicles_filter_by_year(
    admin_client,
    auth_client,
):
    admin_client.post(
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

    admin_client.post(
        "/api/vehicles",
        json={
            "make": "Honda",
            "model": "Civic",
            "year": 2018,
            "price": 18000.00,
            "mileage": 50000,
            "color": "Black",
            "status": "AVAILABLE",
        },
    )

    response = auth_client.get(
        "/api/vehicles?min_year=2020&max_year=2025"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 1

    assert all(
        2020 <= vehicle["year"] <= 2025
        for vehicle in data
    )


# =========================================================
# SORT BY PRICE - ASCENDING
# =========================================================

def test_get_vehicles_sort_by_price(
    admin_client,
    auth_client,
):
    admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 30000.00,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    admin_client.post(
        "/api/vehicles",
        json={
            "make": "Honda",
            "model": "Civic",
            "year": 2023,
            "price": 20000.00,
            "mileage": 15000,
            "color": "Black",
            "status": "AVAILABLE",
        },
    )

    response = auth_client.get(
        "/api/vehicles?sort_by=price&sort_order=asc"
    )

    assert response.status_code == 200

    data = response.json()

    prices = [
        float(vehicle["price"])
        for vehicle in data
    ]

    assert prices == sorted(prices)


# =========================================================
# SORT BY PRICE - DESCENDING
# =========================================================

def test_get_vehicles_sort_by_price_desc(
    admin_client,
    auth_client,
):
    admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 30000.00,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    admin_client.post(
        "/api/vehicles",
        json={
            "make": "Honda",
            "model": "Civic",
            "year": 2023,
            "price": 20000.00,
            "mileage": 15000,
            "color": "Black",
            "status": "AVAILABLE",
        },
    )

    response = auth_client.get(
        "/api/vehicles?sort_by=price&sort_order=desc"
    )

    assert response.status_code == 200

    data = response.json()

    prices = [
        float(vehicle["price"])
        for vehicle in data
    ]

    assert prices == sorted(
        prices,
        reverse=True,
    )


# =========================================================
# PAGINATION
# =========================================================

def test_get_vehicles_pagination(
    admin_client,
    auth_client,
):
    for i in range(5):
        response = admin_client.post(
            "/api/vehicles",
            json={
                "make": "Toyota",
                "model": f"Model{i}",
                "year": 2020 + i,
                "price": 20000.00 + (i * 1000),
                "mileage": 10000 + (i * 1000),
                "color": "White",
                "status": "AVAILABLE",
            },
        )

        assert response.status_code == 201

    response = auth_client.get(
        "/api/vehicles?page=1&limit=2"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2


# =========================================================
# INVALID PAGINATION
# =========================================================

def test_get_vehicles_invalid_pagination(auth_client):
    response = auth_client.get(
        "/api/vehicles?page=0&limit=0"
    )

    assert response.status_code == 422


# =========================================================
# INVALID PRICE
# =========================================================

def test_create_vehicle_with_invalid_price(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": -5000,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 422


# =========================================================
# INVALID MILEAGE
# =========================================================

def test_create_vehicle_with_invalid_mileage(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 28500.00,
            "mileage": -100,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 422


# =========================================================
# INVALID YEAR
# =========================================================

def test_create_vehicle_with_invalid_year(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 1500,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 422


# =========================================================
# MISSING MAKE
# =========================================================

def test_create_vehicle_without_make(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "model": "Camry",
            "year": 2024,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 422


# =========================================================
# MISSING MODEL
# =========================================================

def test_create_vehicle_without_model(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "year": 2024,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 422


# =========================================================
# UNAUTHENTICATED CREATE
# =========================================================

def test_create_vehicle_without_authentication_returns_401(client):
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
    

# =========================================================
# ADDITIONAL VALIDATION / EDGE-CASE TESTS
# =========================================================


def test_create_vehicle_with_invalid_status(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
            "status": "INVALID_STATUS",
        },
    )

    assert response.status_code == 422


def test_create_vehicle_with_empty_make(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "",
            "model": "Camry",
            "year": 2024,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 422


def test_create_vehicle_with_empty_model(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "",
            "year": 2024,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 422


def test_get_vehicles_with_combined_filters(admin_client):
    vehicles = [
        {
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
        {
            "make": "Toyota",
            "model": "Corolla",
            "year": 2018,
            "price": 18000.00,
            "mileage": 50000,
            "color": "Black",
            "status": "SOLD",
        },
        {
            "make": "Honda",
            "model": "Civic",
            "year": 2024,
            "price": 26000.00,
            "mileage": 15000,
            "color": "Blue",
            "status": "AVAILABLE",
        },
    ]

    for vehicle in vehicles:
        response = admin_client.post(
            "/api/vehicles",
            json=vehicle,
        )

        assert response.status_code == 201

    response = admin_client.get(
        "/api/vehicles"
        "?make=Toyota"
        "&min_price=20000"
        "&max_price=30000"
        "&status=AVAILABLE"
        "&min_year=2020"
        "&max_year=2025"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 1

    for vehicle in data:
        assert vehicle["make"] == "Toyota"
        assert vehicle["status"] == "AVAILABLE"
        assert 20000 <= vehicle["price"] <= 30000
        assert 2020 <= vehicle["year"] <= 2025


def test_get_vehicles_with_invalid_sort_order(admin_client):
    response = admin_client.get(
        "/api/vehicles?sort_by=price&sort_order=invalid"
    )

    assert response.status_code == 200


def test_login_with_wrong_password(client):
    email = "wrong_password_test@example.com"

    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "Wrong Password User",
            "email": email,
            "password": "CorrectPassword123",
        },
    )

    assert register_response.status_code in (200, 201)

    login_response = client.post(
        "/api/auth/login",
        json={
            "email": email,
            "password": "WrongPassword123",
        },
    )

    assert login_response.status_code == 401


def test_invalid_jwt_returns_401(client):
    response = client.get(
        "/api/vehicles",
        headers={
            "Authorization": "Bearer invalid.jwt.token"
        },
    )

    assert response.status_code == 401
    
def test_create_vehicle_with_invalid_status(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
            "status": "INVALID_STATUS",
        },
    )

    assert response.status_code == 422


def test_create_vehicle_without_status_uses_available(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 28500.00,
            "mileage": 12000,
            "color": "White",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["status"] == "AVAILABLE"


def test_update_vehicle_with_invalid_status(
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

    response = admin_client.put(
        f"/api/vehicles/{vehicle_id}",
        json={
            "status": "INVALID_STATUS",
        },
    )

    assert response.status_code == 422


def test_create_vehicle_with_zero_price(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 0,
            "mileage": 12000,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 422


def test_create_vehicle_with_negative_mileage(admin_client):
    response = admin_client.post(
        "/api/vehicles",
        json={
            "make": "Toyota",
            "model": "Camry",
            "year": 2024,
            "price": 28500.00,
            "mileage": -1,
            "color": "White",
            "status": "AVAILABLE",
        },
    )

    assert response.status_code == 422

