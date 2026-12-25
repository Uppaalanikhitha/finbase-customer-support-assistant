export default function ErrorMessage({ error, onDismiss }) {
  if (!error) {
    return null;
  }

  return (
    <div className="error-message" role="alert">
      <div>
        <strong>Something went wrong</strong>
        <p>{error}</p>
      </div>

      <button
        type="button"
        onClick={onDismiss}
        aria-label="Dismiss error"
      >
        ×
      </button>
    </div>
  );
}