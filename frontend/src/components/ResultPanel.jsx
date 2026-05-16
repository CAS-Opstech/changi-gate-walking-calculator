export default function ResultPanel({ result }) {
  if (!result) return null;

  return (
    <section className="result-panel" aria-live="polite">
      <div className="result-label">Estimated walking time</div>
      <div className="time-result">{result.formatted_time}</div>
      {result.warnings?.length > 0 && <div className="info-message">{result.warnings[0]}</div>}
      <div className="path-result">
        <strong>Computed path:</strong> {result.path.join(' -> ')}
      </div>
      <div className="distance-note">
        Distance is unavailable because the source calculator stores walking time only.
      </div>
    </section>
  );
}
