export default function LoadingIndicator() {
  return (
    <div className="loading-indicator" role="status">
      <div className="message-avatar">F</div>

      <div className="loading-content">
        <strong>FinBase Assistant</strong>

        <div className="loading-dots" aria-hidden="true">
          <span></span>
          <span></span>
          <span></span>
        </div>

        <p>Searching the knowledge base...</p>
      </div>
    </div>
  );
}