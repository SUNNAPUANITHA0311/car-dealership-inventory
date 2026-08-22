import { useState } from "react";
import { useNavigate } from "react-router-dom";

import api from "../services/api";

function AddVehicle() {
  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    make: "",
    model: "",
    year: "",
    price: "",
    mileage: "",
    color: "",
    status: "AVAILABLE",
  });

  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (event) => {
    const { name, value } = event.target;

    setFormData((previous) => ({
      ...previous,
      [name]: value,
    }));

    setError("");
  };

  const validateForm = () => {
    if (!formData.make.trim()) {
      return "Make is required.";
    }

    if (!formData.model.trim()) {
      return "Model is required.";
    }

    if (!formData.color.trim()) {
      return "Color is required.";
    }

    const year = Number(formData.year);
    const price = Number(formData.price);
    const mileage = Number(formData.mileage);

    if (!Number.isInteger(year) || year < 1900 || year > 2100) {
      return "Year must be between 1900 and 2100.";
    }

    if (!Number.isFinite(price) || price <= 0) {
      return "Price must be greater than 0.";
    }

    if (!Number.isInteger(mileage) || mileage < 0) {
      return "Mileage must be 0 or greater.";
    }

    if (!["AVAILABLE", "SOLD"].includes(formData.status)) {
      return "Invalid vehicle status.";
    }

    return "";
  };

  const handleSubmit = async (event) => {
    event.preventDefault();

    setError("");

    const validationError = validateForm();

    if (validationError) {
      setError(validationError);
      return;
    }

    setLoading(true);

    try {
      await api.post("/api/vehicles", {
        make: formData.make.trim(),
        model: formData.model.trim(),
        year: Number(formData.year),
        price: Number(formData.price),
        mileage: Number(formData.mileage),
        color: formData.color.trim(),
        status: formData.status,
      });

      navigate("/dashboard");
    } catch (error) {
      if (error.response?.status === 401) {
        navigate("/login");
        return;
      }

      if (error.response?.status === 403) {
        setError(
          "You do not have permission to add vehicles."
        );
        return;
      }

      setError(
        error.response?.data?.detail ||
          "Failed to add vehicle. Please check your details."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-card">
        <h1>Car Dealership Inventory</h1>

        <h2>Add Vehicle</h2>

        <p className="auth-subtitle">
          Add a new vehicle to the dealership inventory.
        </p>

        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label htmlFor="make">Make</label>

            <input
              id="make"
              name="make"
              type="text"
              value={formData.make}
              onChange={handleChange}
              placeholder="Toyota"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="model">Model</label>

            <input
              id="model"
              name="model"
              type="text"
              value={formData.model}
              onChange={handleChange}
              placeholder="Camry"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="year">Year</label>

            <input
              id="year"
              name="year"
              type="number"
              value={formData.year}
              onChange={handleChange}
              min="1900"
              max="2100"
              placeholder="2024"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="price">Price</label>

            <input
              id="price"
              name="price"
              type="number"
              value={formData.price}
              onChange={handleChange}
              min="0.01"
              step="0.01"
              placeholder="28500"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="mileage">Mileage</label>

            <input
              id="mileage"
              name="mileage"
              type="number"
              value={formData.mileage}
              onChange={handleChange}
              min="0"
              step="1"
              placeholder="12000"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="color">Color</label>

            <input
              id="color"
              name="color"
              type="text"
              value={formData.color}
              onChange={handleChange}
              placeholder="White"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="status">Status</label>

            <select
              id="status"
              name="status"
              value={formData.status}
              onChange={handleChange}
            >
              <option value="AVAILABLE">AVAILABLE</option>
              <option value="SOLD">SOLD</option>
            </select>
          </div>

          <button
            type="submit"
            disabled={loading}
          >
            {loading
              ? "Adding Vehicle..."
              : "Add Vehicle"}
          </button>

          <button
            type="button"
            onClick={() => navigate("/dashboard")}
          >
            Cancel
          </button>
        </form>
      </div>
    </div>
  );
}

export default AddVehicle;
