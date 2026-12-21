const API_URL = "http://127.0.0.1:8000";
const MAX_SIZE = 5 * 1024 * 1024;

const form = document.getElementById("upload-form");
const emailInput = document.getElementById("email");
const fileInput = document.getElementById("file");
const preview = document.getElementById("preview");
const button = document.getElementById("submit-btn");
const message = document.getElementById("message");

function show(text, type = "") {
  message.textContent = text;
  message.className = type;
}

// Show a preview as soon as a file is chosen
fileInput.addEventListener("change", () => {
  const file = fileInput.files[0];
  if (file) {
    preview.src = URL.createObjectURL(file);
    preview.hidden = false;
  } else {
    preview.hidden = true;
  }
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const file = fileInput.files[0];
  if (!file) return;

  if (file.size > MAX_SIZE) {
    show("File is larger than 5 MB.", "error");
    return;
  }

  const body = new FormData();
  body.append("file", file);
  body.append("email", emailInput.value); // collected now, used on Day 5 for SES

  button.disabled = true;
  show("Uploading...");

  try {
    const response = await fetch(`${API_URL}/upload`, { method: "POST", body });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Upload failed.");
    show(`Uploaded! Image ID: ${data.image_id}`, "success");
  } catch (error) {
    show(error.message, "error");
  } finally {
    button.disabled = false;
  }
});
