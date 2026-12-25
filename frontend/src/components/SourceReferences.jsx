export default function SourceReferences({ sources = [] }) {
  if (sources.length === 0) {
    return null;
  }

  return (
    <section className="source-references">
      <h4>📚 Source References</h4>

      {sources.map((source, index) => (
        <details
          className="source-card"
          key={`${source.document}-${source.page}-${index}`}
        >
          <summary>
            {source.document} — Page {source.page}
          </summary>

          <div className="source-content">
            <p>
              <strong>Section:</strong>{" "}
              {source.section || "Not specified"}
            </p>

            {source.policy_references?.length > 0 && (
              <p>
                <strong>Policy References:</strong>{" "}
                {source.policy_references.join(", ")}
              </p>
            )}

            <p>
              <strong>Retrieved Evidence:</strong>
            </p>

            <div className="source-excerpt">
              {source.excerpt}
            </div>
          </div>
        </details>
      ))}
    </section>
  );
}