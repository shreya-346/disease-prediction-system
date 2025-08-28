const input = document.getElementById("symptomInput");
const suggestionBox = document.getElementById("suggestions");
const selectedBox = document.getElementById("selectedSymptoms");
const resultsDiv = document.getElementById("results");

let allSymptoms = [];
let selectedSymptoms = [];

// Fetch symptoms from backend
fetch("http://127.0.0.1:5000/symptoms")
  .then(res => res.json())
  .then(data => allSymptoms = data);

// Show suggestions
input.addEventListener("input", () => {
  const value = input.value.toLowerCase();
  suggestionBox.innerHTML = "";

  if (!value) return;

  const matches = allSymptoms.filter(symptom =>
    symptom.toLowerCase().startsWith(value) &&
    !selectedSymptoms.includes(symptom)
  );

  matches.forEach(match => {
    const div = document.createElement("div");
    div.classList.add("suggestion");
    div.textContent = match;

    div.addEventListener("click", () => {
      selectedSymptoms.push(match);
      updateSelectedSymptoms();
      input.value = "";
      suggestionBox.innerHTML = "";
    });

    suggestionBox.appendChild(div);
  });
});

// Update selected symptoms display
function updateSelectedSymptoms() {
  selectedBox.innerHTML = "";
  selectedSymptoms.forEach((symptom, index) => {
    const span = document.createElement("span");
    span.textContent = symptom;
    span.classList.add("symptomTag");

    // Add remove button
    const removeBtn = document.createElement("span");
    removeBtn.textContent = " ✕";
    removeBtn.classList.add("removeBtn");
    removeBtn.addEventListener("click", () => {
      selectedSymptoms.splice(index, 1); // remove from array
      updateSelectedSymptoms();          // refresh display
    });

    span.appendChild(removeBtn);
    selectedBox.appendChild(span);
  });
}

// Predict button
document.getElementById("predictBtn").addEventListener("click", () => {
  if (selectedSymptoms.length === 0) {
    alert("Please select at least one symptom.");
    return;
  }

  fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({symptoms: selectedSymptoms})
  })
  .then(res => res.json())
  .then(data => {
    resultsDiv.textContent = JSON.stringify(data, null, 2);
  });
});


// Predict button
document.getElementById("predictBtn").addEventListener("click", () => {
  if (selectedSymptoms.length === 0) {
    alert("Please select at least one symptom.");
    return;
  }

  fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({symptoms: selectedSymptoms})
  })
  .then(res => res.json())
  .then(data => {
    resultsDiv.textContent = JSON.stringify(data, null, 2);
  });
});
