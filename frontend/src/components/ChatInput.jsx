import { useState } from "react";

export default function ChatInput({ onSend, loading }) {
  const [question, setQuestion] = useState("");

  function handleSubmit(event) {
    event.preventDefault();

    const trimmedQuestion = question.trim();

    if (!trimmedQuestion || loading) {
      return;
    }

    onSend(trimmedQuestion);
    setQuestion("");
  }

  return (
    <form className="chat-input-form" onSubmit={handleSubmit}>
      <div className="input-container">
        <input
          type="text"
          placeholder="Ask your question..."
          aria-label="Your financial question"
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          disabled={loading}
          maxLength={2000}
        />

        <button
          type="submit"
          className="send-button"
          disabled={loading || !question.trim()}
        >
          {loading ? "Processing..." : "Send ➤"}
        </button>
      </div>

      <p className="input-disclaimer">
        AI-generated answers are based on the FinBase knowledge base.
        Please verify important financial information using the sources.
      </p>
    </form>
  );
}