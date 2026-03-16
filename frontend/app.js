const apiBase = "http://localhost:8000";

const form = document.getElementById("upload-form");
const fileInput = document.getElementById("resume");
const submitBtn = document.getElementById("submit");
const statusEl = document.getElementById("status");
const resultsSection = document.getElementById("results");
const skillsList = document.getElementById("skills");
const textOutput = document.getElementById("text");
const fileLabelSpan = document.querySelector(".file-label span");

fileInput.addEventListener("change", () => {
  const file = fileInput.files?.[0];
  submitBtn.disabled = !file;
  resultsSection.hidden = true;
  statusEl.textContent = "";
  statusEl.className = "status";

  if (file) {
    fileLabelSpan.textContent = `Selected: ${file.name}`;
  } else {
    fileLabelSpan.textContent = "Select a PDF resume";
  }
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const file = fileInput.files?.[0];
  if (!file) return;

  const formData = new FormData();
  formData.append("file", file);

  submitBtn.disabled = true;
  submitBtn.textContent = "Analyzing...";
  statusEl.textContent = "Analyzing resume...";
  statusEl.className = "status loading";
  resultsSection.hidden = true;

  try {
    const res = await fetch(`${apiBase}/analyze`, {
      method: "POST",
      body: formData,
    });

    if (!res.ok) {
      const error = await res.json();
      throw new Error(error.detail || "Failed to analyze resume");
    }

    const payload = await res.json();

    skillsList.innerHTML = "";
    if (payload.skills?.length) {
      payload.skills.forEach((skill) => {
        const li = document.createElement("li");
        li.textContent = skill;
        skillsList.appendChild(li);
      });
    } else {
      const li = document.createElement("li");
      li.textContent = "No skills detected.";
      li.style.background = "#e2e8f0";
      li.style.color = "#4a5568";
      skillsList.appendChild(li);
    }

    textOutput.textContent = payload.text || "(no text extracted)";

    resultsSection.hidden = false;
    statusEl.textContent = "Analysis complete!";
    statusEl.className = "status success";
  } catch (err) {
    statusEl.textContent = `Error: ${err.message}`;
    statusEl.className = "status error";
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = "Analyze";
  }
});
