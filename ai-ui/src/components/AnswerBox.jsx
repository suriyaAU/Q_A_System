export default function AnswerBox({ data }) {
  if (!data) return null;

  return (
    <div className="card answer-card">
      <h2>💡 Answer</h2>
      <div className="answer-text">
        <p>{data.answer || "No answer available"}</p>
      </div>

      {data.sources && data.sources.length > 0 && (
        <>
          <h3>📚 Sources ({data.sources.length})</h3>
          <div className="sources-container">
            {data.sources.map((s, i) => (
              <div key={i} className="source">
                <strong>📄 {s.doc_id}</strong>
                <p>{s.text ? s.text.slice(0, 300) : "No text available"}...</p>
              </div>
            ))}
          </div>
        </>
      )}

      {data.question && (
        <div className="question-ref">
          <strong>Question:</strong> {data.question}
        </div>
      )}
    </div>
  );
}
