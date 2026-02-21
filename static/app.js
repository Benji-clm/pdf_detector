const form = document.getElementById("score-form");
const nameInput = document.getElementById("name-input");
const resultValue = document.getElementById("result-value");
const resultNote = document.getElementById("result-note");
const submitBtn = document.getElementById("submit-btn");

const setResult = (value, note = "") => {
  resultValue.textContent = value;
  resultNote.textContent = note;
};

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const name = nameInput.value.trim();
  if (!name) {
    setResult("—", "Please enter a name.");
    return;
  }

  submitBtn.disabled = true;
  setResult("...", "Calculating score.");

  try {
    const response = await fetch("/score", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name }),
    });

    const payload = await response.json();
    if (!response.ok) {
      setResult("—", payload.error || "Something went wrong.");
      return;
    }

    const score =
      typeof payload.score === "number"
        ? payload.score.toFixed(4)
        : String(payload.score);
    setResult(score, "Score returned from the local model.");
  } catch (error) {
    setResult("—", "Network error. Is the server running?");
  } finally {
    submitBtn.disabled = false;
  }
});
