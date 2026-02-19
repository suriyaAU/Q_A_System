import { useState } from "react";
import { askQuestion } from "../api";

export default function AskQuestion({ onAnswer }) {
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleAsk = async () => {
    if (!question.trim()) {
      setError("Please enter a question");
      return;
    }
    
    setLoading(true);
    setError("");
    
    try {
      console.log("Asking question:", question);
      const res = await askQuestion(question);
      console.log("Answer response:", res);
      
      if (res.answer) {
        onAnswer(res);
        setError("");
      } else {
        setError("❌ No answer received from server");
      }
    } catch (err) {
      console.error("Question error:", err);
      setError(`❌ Error: ${err.message || "Failed to get answer. Is the backend running?"}`);
      onAnswer(null);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !loading) {
      handleAsk();
    }
  };

  return (
    <div className="card">
      <h2>❓ Ask a Question</h2>
      <input
        type="text"
        placeholder="Ask something about the documents..."
        value={question}
        onChange={e => setQuestion(e.target.value)}
        onKeyPress={handleKeyPress}
        disabled={loading}
      />
      <button onClick={handleAsk} disabled={loading || !question.trim()}>
        {loading ? "🤔 Thinking..." : "Ask"}
      </button>
      {error && <p className="error-message">{error}</p>}
    </div>
  );
}
