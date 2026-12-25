import { useState } from "react";
import Header from "./components/Header";
import SuggestedQuestions from "./components/SuggestedQuestions";
import ChatWindow from "./components/ChatWindow";
import ChatInput from "./components/ChatInput";
import ErrorMessage from "./components/ErrorMessage";
import { sendMessage } from "./services/api";
import "./App.css";

const welcomeMessage = {
  role: "assistant",
  content:
    "Hello! Welcome to FinBase Support. Ask me anything about FinBase's financial products and services.",
  sources: [],
};

function App() {
  const [messages, setMessages] = useState([welcomeMessage]);
  const [conversationId, setConversationId] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSend(question) {
    if (!question.trim() || loading) {
      return;
    }

    setError("");
    setLoading(true);

    setMessages((previous) => [
      ...previous,
      {
        role: "user",
        content: question,
      },
    ]);

    try {
      const response = await sendMessage(
        question,
        conversationId
      );

      setConversationId(response.conversation_id);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: response.answer,
          supported: response.supported,
          sources: response.sources,
        },
      ]);
    } catch (err) {
      setError(
        err.message === "Failed to fetch"
          ? "Unable to connect to the server. Please try again."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  }

  function handleReset() {
    setMessages([welcomeMessage]);
    setConversationId(null);
    setError("");
  }

  return (
    <div className="app">
      <Header
        onReset={handleReset}
        loading={loading}
      />

      <main className="main-container">
        <SuggestedQuestions
          onSelect={handleSend}
          loading={loading}
        />

        <section className="chat-panel">
          <div className="chat-panel-header">
            <h2>FinBase Assistant</h2>
            <span className="online-status">
              AI Support
            </span>
          </div>

          <ChatWindow
            messages={messages}
            loading={loading}
          />

          <ErrorMessage
            error={error}
            onDismiss={() => setError("")}
          />

          <ChatInput
            onSend={handleSend}
            loading={loading}
          />
        </section>
      </main>

      <footer className="app-footer">
        FinBase Support | Powered by RAG Technology
      </footer>
    </div>
  );
}

export default App;