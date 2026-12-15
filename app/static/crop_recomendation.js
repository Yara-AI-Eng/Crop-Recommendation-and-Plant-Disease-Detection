document.getElementById("submitBtn").addEventListener("click", function () {
  // Collect form data
  const formData = {
      Nitrogen: parseFloat(document.getElementById("Nitrogen").value),
      Phosphorus: parseFloat(document.getElementById("Phosphorus").value),
      Potassium: parseFloat(document.getElementById("Potassium").value),
      Temperature: parseFloat(document.getElementById("Temperature").value),
      humidity: parseFloat(document.getElementById("humidity").value),
      ph: parseFloat(document.getElementById("ph").value),
      rainfall: parseFloat(document.getElementById("rainfall").value),
  };

  // Make POST request to the endpoint
  fetch("http://127.0.0.1:5001/predict", {
      method: "POST",
      headers: {
          "Content-Type": "application/json",
      },
      body: JSON.stringify(formData),
  })
  .then((response) => {
      if (!response.ok) {
          throw new Error("Failed to fetch prediction. Please try again.");
      }
      return response.json();
  })
  .then((data) => {
      // Display the prediction result
      document.getElementById("result").innerHTML = `
          <h3 style="color: #990000;">Prediction: ${data.prediction}</h3>
      `;
  })
  .catch((error) => {
      document.getElementById("result").innerHTML = `
          <h3 style="color: red;">Error: ${error.message}</h3>
      `;
  });
});
