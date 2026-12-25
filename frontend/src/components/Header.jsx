export default function Header({ onReset, loading }) {
  return (
    <header className="app-header">
      <div className="brand">
        <div className="brand-logo">F</div>

        <div>
          <h1>FinBase Support</h1>
          <p>AI-powered financial assistance</p>
        </div>
      </div>

      <button
        className="reset-button"
        onClick={onReset}
        disabled={loading}
      >
        + New Conversation
      </button>
    </header>
  );
}