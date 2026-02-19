import { useState } from "react";
import UploadFiles from "./components/UploadFiles";
import AskQuestion from "./components/AskQuestion";
import AnswerBox from "./components/AnswerBox";
import "./App.css";

export default function App() {
  const [answerData, setAnswerData] = useState(null);

  return (
    <div className="container">
      <h1>📄 Document Q&A (RAG + VLM)</h1>
      <UploadFiles />
      <AskQuestion onAnswer={setAnswerData} />
      <AnswerBox data={answerData} />
    </div>
  );
}
