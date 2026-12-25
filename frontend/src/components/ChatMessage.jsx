import SourceReferences from "./SourceReferences";

export default function ChatMessage({ message }) {
  const isUser = message.role === "user";

  return (
    <div className={`chat-message ${isUser ? "user" : "assistant"}`}>
      <div className="message-avatar">
        {isUser ? "U" : "F"}
      </div>

      <div className="message-body">
        <div className="message-name">
          {isUser ? "You" : "FinBase Assistant"}
        </div>

        <div className="message-text">
          {message.content}
        </div>

        {!isUser && message.supported === false && (
          <div className="unsupported-notice">
            ⚠ Information not available in the knowledge base.
          </div>
        )}

        {!isUser && (
          <SourceReferences sources={message.sources || []} />
        )}
      </div>
    </div>
  );
}