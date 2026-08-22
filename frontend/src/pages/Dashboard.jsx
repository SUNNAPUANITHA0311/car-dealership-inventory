import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import api from "../services/api";
import { useAuth } from "../context/AuthContext";

function Dashboard() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const [vehicles, setVehicles] = useState([]);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  // Filters
  const [make, setMake] = useState("");
  const [minPrice, setMinPrice] = useState("");
  const [maxPrice, setMaxPrice] = useState("");
  const [status, setStatus] = useState("");
  const [minYear, setMinYear] = useState("");
  const [maxYear, setMaxYear] = useState("");

  // Sorting
  const [sortBy, setSortBy] = useState("id");
  const [sortOrder, setSortOrder] = useState("asc");

  // Pagination
  const [page, setPage] = useState(1);
  const [limit] = useState(10);

  const fetchVehicles = async (currentPage = page) => {
    try {
      setLoading(true);
      setError("");

      const params = {
        page: currentPage,
        limit,
        sort_by: sortBy,
        sort_order: sortOrder,
      };

      if (make.trim()) {
        params.make = make.trim();
      }

      if (minPrice !== "") {
        params.min_price = minPrice;
      }

      if (maxPrice !== "") {
        params.max_price = maxPrice;
      }

      if (status) {
        params.status = status;
      }

      if (minYear !== "") {
        params.min_year = minYear;
      }

      if (maxYear !== "") {
        params.max_year = maxYear;
      }

      const response = await api.get(
        "/api/vehicles",
        { params }
      );

      setVehicles(response.data);
    } catch (error) {
  console.log("API ERROR:", error.response);

  if (error.response?.status === 401) {
    logout();
    navigate("/login");
    return;
  }

  if (error.response?.status === 400) {
    setError(
      error.response?.data?.detail ||
        "Invalid filter values."
    );
    return;
  }

  setError(
    error.response?.data?.detail ||
      "Failed to load vehicles."
  );
} finally {
  setLoading(false);
}
  };

  useEffect(() => {
    fetchVehicles(page);
  }, [page, sortBy, sortOrder]);

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  const handleApplyFilters = () => {
    setPage(1);
    fetchVehicles(1);
  };

  const handleClearFilters = () => {
    setMake("");
    setMinPrice("");
    setMaxPrice("");
    setStatus("");
    setMinYear("");
    setMaxYear("");

    setPage(1);

    setTimeout(() => {
      fetchVehicles(1);
    }, 0);
  };

  const handleDelete = async (vehicleId) => {
  const confirmed = window.confirm(
    "Are you sure you want to delete this vehicle?"
  );

  if (!confirmed) {
    return;
  }

  try {
  setError("");
  setSuccess("");

  await api.delete(`/api/vehicles/${vehicleId}`);

  const remainingVehicles = vehicles.filter(
    (vehicle) => vehicle.id !== vehicleId
  );

  setSuccess("Vehicle deleted successfully.");

  if (remainingVehicles.length === 0 && page > 1) {
    setPage((previous) => previous - 1);
    return;
  }

  setVehicles(remainingVehicles);
} catch (error) {
    if (error.response?.status === 401) {
      logout();
      navigate("/login");
      return;
    }

    if (error.response?.status === 403) {
      setError(
        "You do not have permission to delete vehicles."
      );
      return;
    }

    if (error.response?.status === 404) {
      setError("Vehicle not found.");
      return;
    }

    setError(
      error.response?.data?.detail ||
        "Failed to delete vehicle."
    );
  }
};

  return (
    <div className="dashboard-page">
      {/* Header */}
      <header className="dashboard-header">
        <div>
          <h1>Car Dealership Inventory</h1>
          <p>Manage your vehicle inventory</p>
        </div>

        <div className="user-section">
          <div>
            <strong>{user?.name}</strong>
            <span>{user?.role}</span>
          </div>

          <button onClick={handleLogout}>
            Logout
          </button>
        </div>
      </header>

      <main className="dashboard-content">
        {/* Title */}
        <div className="dashboard-title">
          <div>
            <h2>Vehicle Inventory</h2>

            <p>
              {vehicles.length} vehicle
              {vehicles.length !== 1 ? "s" : ""} found
            </p>
          </div>

          {(user?.role === "ADMIN" ||
            user?.role === "DEALER") && (
            <button
              onClick={() =>
                navigate("/vehicles/add")
              }
            >
              + Add Vehicle
            </button>
          )}
        </div>

        {/* Filters */}
        <div className="filters">
          <h3>Search & Filters</h3>

          <div className="filter-grid">
            <div className="form-group">
              <label htmlFor="make">
                Make
              </label>

              <input
                id="make"
                type="text"
                placeholder="Toyota"
                value={make}
                onChange={(event) =>
                  setMake(event.target.value)
                }
              />
            </div>

            <div className="form-group">
              <label htmlFor="minPrice">
                Min Price
              </label>

              <input
                id="minPrice"
                type="number"
                min="0"
                placeholder="20000"
                value={minPrice}
                onChange={(event) =>
                  setMinPrice(event.target.value)
                }
              />
            </div>

            <div className="form-group">
              <label htmlFor="maxPrice">
                Max Price
              </label>

              <input
                id="maxPrice"
                type="number"
                min="0"
                placeholder="50000"
                value={maxPrice}
                onChange={(event) =>
                  setMaxPrice(event.target.value)
                }
              />
            </div>

            <div className="form-group">
              <label htmlFor="status">
                Status
              </label>

              <select
                id="status"
                value={status}
                onChange={(event) =>
                  setStatus(event.target.value)
                }
              >
                <option value="">
                  All Statuses
                </option>

                <option value="AVAILABLE">
                  AVAILABLE
                </option>

                <option value="SOLD">
                  SOLD
                </option>
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="minYear">
                Min Year
              </label>

              <input
                id="minYear"
                type="number"
                min="1900"
                max="2100"
                placeholder="2020"
                value={minYear}
                onChange={(event) =>
                  setMinYear(event.target.value)
                }
              />
            </div>

            <div className="form-group">
              <label htmlFor="maxYear">
                Max Year
              </label>

              <input
                id="maxYear"
                type="number"
                min="1900"
                max="2100"
                placeholder="2026"
                value={maxYear}
                onChange={(event) =>
                  setMaxYear(event.target.value)
                }
              />
            </div>
          </div>

          <div className="filter-actions">
            <button
              type="button"
              onClick={handleApplyFilters}
            >
              Apply Filters
            </button>

            <button
              type="button"
              onClick={handleClearFilters}
            >
              Clear Filters
            </button>
          </div>
        </div>

        {/* Sorting */}
        <div className="sorting">
          <div className="form-group">
            <label htmlFor="sortBy">
              Sort By
            </label>

            <select
              id="sortBy"
              value={sortBy}
              onChange={(event) =>
                setSortBy(event.target.value)
              }
            >
              <option value="id">
                ID
              </option>

              <option value="price">
                Price
              </option>

              <option value="year">
                Year
              </option>

              <option value="mileage">
                Mileage
              </option>
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="sortOrder">
              Order
            </label>

            <select
              id="sortOrder"
              value={sortOrder}
              onChange={(event) =>
                setSortOrder(event.target.value)
              }
            >
              <option value="asc">
                Ascending
              </option>

              <option value="desc">
                Descending
              </option>
            </select>
          </div>
        </div>

        {/* Error */}
        {error && (
          <div className="error-message">
            {error}
          </div>
        )}
        {success && (
  <div className="success-message">
    {success}
  </div>
)}

        {/* Loading */}
        {loading && (
          <div className="loading">
            Loading vehicles...
          </div>
        )}

        {/* Empty state */}
        {!loading &&
          !error &&
          vehicles.length === 0 && (
            <div className="empty-state">
              <h3>No vehicles found</h3>

              <p>
                Try changing your filters or add
                a new vehicle.
              </p>
            </div>
          )}

        {/* Vehicle table */}
        {!loading &&
          vehicles.length > 0 && (
            <div className="table-container">
              <table>
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>Vehicle</th>
                    <th>Year</th>
                    <th>Price</th>
                    <th>Mileage</th>
                    <th>Color</th>
                    <th>Status</th>
                    <th>Actions</th>
                  </tr>
                </thead>

                <tbody>
                  {vehicles.map((vehicle) => (
                    <tr key={vehicle.id}>
                      <td>{vehicle.id}</td>

                      <td>
                        <strong>
                          {vehicle.make}{" "}
                          {vehicle.model}
                        </strong>
                      </td>

                      <td>{vehicle.year}</td>

                      <td>
                        ₹
                        {Number(
                          vehicle.price
                        ).toLocaleString("en-IN")}
                      </td>

                      <td>
                        {Number(
                          vehicle.mileage
                        ).toLocaleString("en-IN")}{" "}
                        km
                      </td>

                      <td>
                        {vehicle.color}
                      </td>

                      <td>
                        <span
                          className={`status status-${vehicle.status.toLowerCase()}`}
                        >
                          {vehicle.status}
                        </span>
                      </td>

                      <td>
                        <button
                          className="view-button"
                          onClick={() =>
                            navigate(
                              `/vehicles/${vehicle.id}`
                            )
                          }
                        >
                          View
                        </button>

                        {(user?.role === "ADMIN" ||
                          user?.role === "DEALER") && (
                          <>
                            <button
                              onClick={() =>
                                navigate(
                                  `/vehicles/${vehicle.id}/edit`
                                )
                              }
                            >
                              Edit
                            </button>

                            <button
                              onClick={() =>
                                handleDelete(
                                  vehicle.id
                                )
                              }
                            >
                              Delete
                            </button>
                          </>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

        {/* Pagination */}
        <div className="pagination">
          <button
            type="button"
            disabled={page === 1 || loading}
            onClick={() =>
              setPage((previous) => previous - 1)
            }
          >
            ← Previous
          </button>

          <span>
            Page <strong>{page}</strong>
          </span>

          <button
            type="button"
            disabled={
              loading || vehicles.length < limit
            }
            onClick={() =>
              setPage((previous) => previous + 1)
            }
          >
            Next →
          </button>
        </div>
      </main>
    </div>
  );
}

export default Dashboard;

