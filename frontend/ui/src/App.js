import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [prediction, setPrediction] = useState("");

  // Handle file input
  const handleFileChange = (e) => {
    setSelectedFile(e.target.files[0]);
    setPrediction(""); // Reset previous prediction
  };

  // Send image to backend
  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!selectedFile) {
      alert("Please select a fingerprint image!");
      return;
    }

    const formData = new FormData();
    formData.append("file", selectedFile);

    try {
      const res = await axios.post(
        "http://127.0.0.1:5000/predict",
        formData,
        {
          headers: { "Content-Type": "multipart/form-data" },
        }
      );
      setPrediction(res.data.blood_group);
    } catch (err) {
      console.error(err);
      alert("Error predicting blood group. Make sure backend is running.");
    }
  };

  return (
    <div className="App">
      <h1>Fingerprint to Blood Group Prediction</h1>
      <form onSubmit={handleSubmit}>
        <input type="file" accept="image/*" onChange={handleFileChange} />
        <button type="submit">Predict Blood Group</button>
      </form>

      {prediction && (
        <div className="result">
          <h2>Predicted Blood Group: {prediction}</h2>
        </div>
      )}
    </div>
  );
}

export default App;
