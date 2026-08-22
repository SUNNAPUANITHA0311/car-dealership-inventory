import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";

import api from "../services/api";

function VehicleDetails() {
  const { vehicleId } = useParams();
  const navigate = useNavigate();

  const [vehicle, setVehicle] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchVehicle = async () => {
      try {
        const response = await api.get(
          `/api/vehicles/${vehicleId}`
        );

        setVehicle(response.data);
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

  if (loading) {
    return (
      <div className="auth-page">
        <div className="auth-card">
          <h2>Loading vehicle...</h2>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="auth-page">
        <div className="auth-card">
          <h2>Vehicle Details</h2>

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

        <h2>
          {vehicle.make} {vehicle.model}
        </h2>

        <p className="auth-subtitle">
          Vehicle Details
        </p>

        <div className="vehicle-details">
          <p>
            <strong>ID:</strong> {vehicle.id}
          </p>

          <p>
            <strong>Make:</strong> {vehicle.make}
          </p>

          <p>
            <strong>Model:</strong> {vehicle.model}
          </p>

          <p>
            <strong>Year:</strong> {vehicle.year}
          </p>

          <p>
            <strong>Price:</strong> ₹
            {Number(vehicle.price).toLocaleString("en-IN")}
          </p>

          <p>
            <strong>Mileage:</strong>{" "}
            {Number(vehicle.mileage).toLocaleString("en-IN")} km
          </p>

          <p>
            <strong>Color:</strong> {vehicle.color}
          </p>

          <p>
            <strong>Status:</strong> {vehicle.status}
          </p>

          <p>
            <strong>Created:</strong>{" "}
            {new Date(
              vehicle.created_at
            ).toLocaleString()}
          </p>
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

export default VehicleDetails;