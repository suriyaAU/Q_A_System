const API_BASE = "http://localhost:8000";

export async function uploadFiles(files) {
  const formData = new FormData();
  files.forEach(file => formData.append("files", file));

  const res = await fetch(`${API_BASE}/upload-multiple`, {
    method: "POST",
    body: formData
  });

  return res.json();
}

export async function askQuestion(question) {
  const res = await fetch(
    `${API_BASE}/query?question=${encodeURIComponent(question)}`,
    { method: "POST" }
  );

  return res.json();
}
