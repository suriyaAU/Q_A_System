import { useState } from "react";
import { uploadFiles } from "../api";

export default function UploadFiles() {
  const [files, setFiles] = useState([]);
  const [status, setStatus] = useState("");
  const [loading, setLoading] = useState(false);
  const [uploadResult, setUploadResult] = useState(null);
  const [error, setError] = useState("");

  const handleUpload = async () => {
    if (files.length === 0) {
      setError("Please select at least one file");
      return;
    }
    
    setLoading(true);
    setStatus("⏳ Uploading and indexing...");
    setError("");
    setUploadResult(null);
    
    try {
      const res = await uploadFiles(Array.from(files));
      console.log("Upload response:", res);
      
      setUploadResult(res);
      setStatus(`✅ ${res.message || "Files uploaded successfully!"}`);
      
      // Clear file input after successful upload
      document.querySelector('input[type="file"]').value = '';
      setFiles([]);
    } catch (err) {
      console.error("Upload error:", err);
      setError(`❌ Error: ${err.message || "Failed to upload files. Is the backend running?"}`);
      setStatus("");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card">
      <h2>📤 Upload Documents</h2>
      <input
        type="file"
        multiple
        accept=".pdf,.png,.jpg,.jpeg,.txt"
        onChange={e => setFiles(e.target.files)}
        disabled={loading}
      />
      {files.length > 0 && (
        <p style={{color: '#818cf8', marginTop: '10px'}}>
          {files.length} file(s) selected
        </p>
      )}
      <button onClick={handleUpload} disabled={loading || files.length === 0}>
        {loading ? "⏳ Uploading..." : "Upload"}
      </button>
      
      {status && <p className="status-message">{status}</p>}
      {error && <p className="error-message">{error}</p>}
      
      {uploadResult && uploadResult.files && (
        <div className="upload-details">
          <h3>Upload Details:</h3>
          {uploadResult.files.map((file, idx) => (
            <div key={idx} className="file-info">
              <span>📄 {file.filename}</span>
              <span className="chunks-count">{file.chunks} chunks</span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
