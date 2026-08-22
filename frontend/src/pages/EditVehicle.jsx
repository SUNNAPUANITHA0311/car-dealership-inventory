import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";

import api from "../services/api";

function EditVehicle() {
  const { vehicleId } = useParams();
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

  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchVehicle = async () => {
      try {
        const response = await api.get(
          `/api/vehicles/${vehicleId}`
        );

        const vehicle = response.data;

        setFormData({
          make: vehicle.make,
          model: vehicle.model,
          year: vehicle.year,
          price: vehicle.price,
          mileage: vehicle.mileage,
          color: vehicle.color,
          status: vehicle.status,
        });
      } catch (error) {
        if (error.response?.status === 401) {
          navigate("/login");
          return;
        }

        if (error.response?.status === 404) {
          setError("Vehicle not found.");
          return;
        }

        setError(
          error.response?.data?.detail ||
            "Failed to load vehicle."
        );
      } finally {
        setLoading(false);
      }
    };

    fetchVehicle();
  }, [vehicleId, navigate]);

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

    setSaving(true);

    try {
      await api.put(`/api/vehicles/${vehicleId}`, {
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
          "You do not have permission to edit vehicles."
        );
        return;
      }

      if (error.response?.status === 404) {
        setError("Vehicle not found.");
        return;
      }

      setError(
        error.response?.data?.detail ||
          "Failed to update vehicle."
      );
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <div className="auth-page">
        <div className="auth-card">
          <h2>Loading vehicle...</h2>
        </div>
      </div>
    );
  }

  if (error && !formData.make) {
    return (
      <div className="auth-page">
        <div className="auth-card">
          <h2>Edit Vehicle</h2>

          <div className="error-message">
            {error}
          </div>

          <button
            type="button"
            onClick={() => navigate("/dashboard")}
          >
            Back to Dashboard
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="auth-page">
      <div className="auth-card">
        <h1>Car Dealership Inventory</h1>

        <h2>Edit Vehicle</h2>

        <p className="auth-subtitle">
          Update vehicle information.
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
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="year">Year</label>

            <input
              id="year"
              name="year"
              type="number"
              min="1900"
              max="2100"
              value={formData.year}
              onChange={handleChange}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="price">Price</label>

            <input
              id="price"
              name="price"
              type="number"
              min="0.01"
              step="0.01"
              value={formData.price}
              onChange={handleChange}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="mileage">Mileage</label>

            <input
              id="mileage"
              name="mileage"
              type="number"
              min="0"
              step="1"
              value={formData.mileage}
              onChange={handleChange}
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
            disabled={saving}
          >
            {saving
              ? "Saving Changes..."
              : "Save Changes"}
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

export default EditVehicle;
