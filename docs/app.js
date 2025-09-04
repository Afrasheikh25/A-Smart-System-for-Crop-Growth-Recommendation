document.getElementById("irrigationForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const formData = new FormData(e.target);
  const data = Object.fromEntries(formData.entries());
  Object.keys(data).forEach(k => {
    if(!isNaN(data[k])) data[k] = parseFloat(data[k]);
  });

  const res = await fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  });

  const result = await res.json();
  document.getElementById("result").innerHTML = `
    <h3>Result</h3>
    <p><b>Needs Irrigation:</b> ${result.needs_irrigation ? "Yes" : "No"}</p>
    <p><b>Probability:</b> ${result.probability}</p>
    <p><b>Suggested Water:</b> ${result.suggested_mm} mm</p>
    <p><b>Reasons:</b> ${result.reasons.join(", ")}</p>
  `;
});
function showRequirements() {
  const cropName = document.getElementById("cropInput").value.trim().toLowerCase();
  let data = cropRequirements[cropName];

  // If crop not in dictionary → assign default values
  if (!data) {
    data = {
      moisture: 60,
      temp: 22,
      rainfall: 80,
      humidity: 50,
      soilType: "Loamy Soil",
      soilPH: "6.0 - 7.5",
      nutrients: "NPK Balanced Fertilizer",
      irrigation: "Moderate Irrigation Required",
      duration: "90 - 120 days"
    };
    alert("Crop not found in database. Showing general/default requirements.");
  }

  // Update bar chart
  cropChart.data.datasets[0].data = [data.moisture, data.temp, data.rainfall];
  cropChart.update();

  // Update table
  const tbody = document.querySelector("#requirementsTable tbody");
  tbody.innerHTML = `
    <tr><td>Soil Moisture</td><td>${data.moisture}%</td></tr>
    <tr><td>Temperature</td><td>${data.temp} °C</td></tr>
    <tr><td>Rainfall</td><td>${data.rainfall} mm</td></tr>
    <tr><td>Humidity</td><td>${data.humidity}%</td></tr>
    <tr><td>Soil Type</td><td>${data.soilType}</td></tr>
    <tr><td>Soil pH</td><td>${data.soilPH}</td></tr>
    <tr><td>Nutrient Requirement</td><td>${data.nutrients}</td></tr>
    <tr><td>Irrigation</td><td>${data.irrigation}</td></tr>
    <tr><td>Crop Duration</td><td>${data.duration}</td></tr>
  `;
}
