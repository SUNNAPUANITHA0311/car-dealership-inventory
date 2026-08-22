# 🚗 Car Dealership Inventory System

A full-stack **Car Dealership Inventory Management System** built with **FastAPI, PostgreSQL, React, and JWT authentication**.

The application allows authorized dealership staff to manage vehicle inventory while authenticated users can browse and filter available vehicles.

---

## ✨ Features

### 🔐 Authentication & Authorization

* User registration and login
* JWT-based authentication
* Secure password hashing
* Protected API endpoints
* Role-based access control
* Supported roles:

  * `USER`
  * `DEALER`
  * `ADMIN`

### 🚘 Vehicle Management

* Add vehicles
* View all vehicles
* View vehicle by ID
* Update vehicle information
* Delete vehicles
* Vehicle status management:

  * `AVAILABLE`
  * `SOLD`
  * `RESERVED`

### 🔎 Filtering

Vehicles can be filtered by:

* Make
* Minimum price
* Maximum price
* Status
* Minimum year
* Maximum year

### ↕️ Sorting

Vehicles can be sorted by:

* ID
* Price
* Year
* Mileage

Both ascending and descending order are supported.

### 📄 Pagination

The vehicle listing API supports:

* Page number
* Result limit
* Maximum 100 results per request

### 🧪 Testing

The backend includes automated tests covering:

* Authentication
* Authorization
* Vehicle CRUD operations
* Validation
* Filtering
* Sorting
* Pagination
* JWT authentication
* Role permissions

Current test result:

**53 tests passed ✅**

---

# 🏗️ Tech Stack

## Backend

* Python
* FastAPI
* SQLAlchemy
* PostgreSQL
* Alembic
* Pydantic
* JWT
* pwdlib
* Pytest
* Uvicorn

## Frontend

* React
* React Router
* Axios
* Vite
* CSS

## Deployment

* Render
* Render PostgreSQL

---

# 📁 Project Structure

```text
car-dealership-inventory/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── auth.py
│   │   │   ├── deps.py
│   │   │   └── vehicles.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── security.py
│   │   │
│   │   ├── db/
│   │   │   └── database.py
│   │   │
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   └── vehicle.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── auth.py
│   │   │   └── vehicle.py
│   │   │
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   └── vehicle_service.py
│   │   │
│   │   ├── main.py
│   │   └── __init__.py
│   │
│   ├── alembic/
│   ├── tests/
│   ├── requirements.txt
│   ├── alembic.ini
│   ├── pytest.ini
│   └── create_admin.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── index.css
│   │
│   ├── package.json
│   └── vite.config.js
│
├── .env.example
├── .gitignore
└── README.md
```

---

# ⚙️ Backend Setup

## 1. Clone the repository

```bash
git clone https://github.com/SUNNAPUANITHA0311/car-dealership-inventory.git
cd car-dealership-inventory
```

## 2. Create a virtual environment

### Windows

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

## 3. Install dependencies

```powershell
cd backend
pip install -r requirements.txt
```

---

# 🗄️ Database Configuration

This project uses PostgreSQL.

Create a PostgreSQL database named:

```text
car_dealership
```

Create a test database named:

```text
car_dealership_test
```

Create a `.env` file inside the `backend` directory.

Example:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/car_dealership

TEST_DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/car_dealership_test

JWT_SECRET_KEY=your-secret-key

JWT_ALGORITHM=HS256

JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
```

⚠️ **Never commit your `.env` file to GitHub.**

---

# 🗃️ Database Migrations

Apply Alembic migrations:

```powershell
alembic upgrade head
```

---

# 👤 Create Admin User

The project includes a script for creating an administrator.

```powershell
python create_admin.py
```

Follow the prompts to create the admin account.

---

# ▶️ Run the Backend

From the `backend` directory:

```powershell
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

---

# 📚 API Documentation

FastAPI automatically provides interactive API documentation.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

Swagger can be used to test:

* Registration
* Login
* Authentication
* Vehicle creation
* Vehicle listing
* Vehicle filtering
* Vehicle sorting
* Vehicle updating
* Vehicle deletion

---

# 🔑 Authentication

The API uses **JWT Bearer authentication**.

After logging in, copy the returned access token.

In Swagger:

1. Click **Authorize**
2. Enter the token
3. Click **Authorize**
4. Protected endpoints can now be tested.

The frontend automatically attaches the JWT token to API requests using an Axios interceptor.

---

# 🚘 Vehicle API

## Create Vehicle

```http
POST /api/vehicles
```

Requires:

```text
ADMIN
DEALER
```

Example:

```json
{
  "make": "Toyota",
  "model": "Camry",
  "year": 2024,
  "price": 28500.00,
  "mileage": 12000,
  "color": "White",
  "status": "AVAILABLE"
}
```

---

## Get Vehicles

```http
GET /api/vehicles
```

Optional filters:

```text
make
min_price
max_price
status
min_year
max_year
sort_by
sort_order
page
limit
```

Example:

```text
/api/vehicles?make=Toyota&min_price=20000&max_price=40000&sort_by=price&sort_order=asc&page=1&limit=10
```

---

## Get Vehicle by ID

```http
GET /api/vehicles/{vehicle_id}
```

Example:

```text
/api/vehicles/1
```

---

## Update Vehicle

```http
PUT /api/vehicles/{vehicle_id}
```

Requires:

```text
ADMIN
DEALER
```

Example:

```json
{
  "price": 27000,
  "mileage": 15000,
  "color": "Black"
}
```

---

## Delete Vehicle

```http
DELETE /api/vehicles/{vehicle_id}
```

Requires:

```text
ADMIN
DEALER
```

---

# 🧪 Running Tests

From the `backend` directory:

```powershell
pytest -v
```

The project currently contains **53 automated tests** covering authentication, authorization, validation, vehicle management, filtering, sorting, and pagination.

Expected result:

```text
53 passed
```

---

# 💻 Frontend Setup

Open a new terminal.

From the project root:

```powershell
cd frontend
```

Install dependencies:

```powershell
npm install
```

Run the development server:

```powershell
npm run dev
```

The frontend will normally be available at:

```text
http://localhost:5173
```

---

# 🌐 Frontend API Configuration

The frontend communicates with the FastAPI backend through Axios.

The API service is located at:

```text
frontend/src/services/api.js
```

During local development, the backend URL is:

```text
http://127.0.0.1:8000
```

For production deployment, this URL should be changed to the deployed backend URL.

---

# 🔒 Security

The project implements several security practices:

* Passwords are hashed before storage.
* JWT tokens are used for authentication.
* Protected endpoints require authentication.
* Role-based authorization restricts vehicle management operations.
* Environment variables are used for database credentials and JWT secrets.
* Sensitive `.env` files are excluded from Git.

---

# 🚀 Deployment

The application is designed to be deployed using:

* **Render PostgreSQL** for the database
* **Render Web Service** for the FastAPI backend
* A static hosting service such as Render Static Site for the React frontend

### Backend deployment

The backend service uses:

```text
Python 3
```

Build dependencies:

```bash
pip install -r requirements.txt
```

Start command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

Production environment variables include:

```text
DATABASE_URL
TEST_DATABASE_URL
JWT_SECRET_KEY
JWT_ALGORITHM
JWT_ACCESS_TOKEN_EXPIRE_MINUTES
```

> `TEST_DATABASE_URL` is required by the current application settings configuration.

---

# ❤️ Health Check

The deployed API can provide a health endpoint such as:

```http
GET /health
```

Example response:

```json
{
  "status": "healthy",
  "service": "car-dealership-api"
}
```

---

# 🔄 Application Flow

```text
             ┌──────────────────┐
             │   React Frontend │
             └────────┬─────────┘
                      │
                      │ HTTP / JSON
                      ▼
             ┌──────────────────┐
             │   FastAPI API    │
             └────────┬─────────┘
                      │
             ┌────────┴─────────┐
             │                  │
             ▼                  ▼
      ┌──────────────┐    ┌──────────────┐
      │ JWT Security │    │   Services   │
      └──────────────┘    └──────┬───────┘
                                 │
                                 ▼
                         ┌──────────────┐
                         │  SQLAlchemy  │
                         └──────┬───────┘
                                │
                                ▼
                         ┌──────────────┐
                         │  PostgreSQL  │
                         └──────────────┘
```

---

# 🎯 Project Objectives

This project demonstrates practical implementation of:

* REST API development
* Full-stack application architecture
* Authentication and authorization
* Role-based access control
* PostgreSQL database integration
* SQLAlchemy ORM
* Database migrations
* API validation
* Filtering and sorting
* Pagination
* Automated testing
* React frontend development
* Git/GitHub workflow
* Cloud deployment

---

# 🧪 Testing Strategy

The backend follows a test-driven approach with tests covering:

```text
Authentication
      ↓
Authorization
      ↓
CRUD Operations
      ↓
Input Validation
      ↓
Filtering
      ↓
Sorting
      ↓
Pagination
      ↓
Error Handling
```

All currently implemented tests pass successfully.

---

# 📌 Future Improvements

Possible future enhancements include:

* Vehicle image uploads
* Advanced search
* Multiple dealership locations
* Customer management
* Sales/order management
* Vehicle purchase workflow
* Dashboard analytics
* Email notifications
* Refresh tokens
* Production logging
* Rate limiting
* CI/CD with GitHub Actions
* Automated deployment

---

Candidate:**Anitha Sunnapu**

B.Tech — Computer Science & Engineering (AI & ML)

GitHub: **SUNNAPUANITHA0311**

---

This project is intended for educational and portfolio purposes.
