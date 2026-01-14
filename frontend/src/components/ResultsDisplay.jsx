export default function ResultsDisplay({ results }) {
  if (!results || results.length === 0) {
    return <p>No results found</p>;
  }

  return (
    <div className="results-grid">
      {results.map((result) => (
        <div key={result.scene_id} className="result-card">
          <div className="result-info">
            <p>Video: {result.video_id.slice(0, 8)}</p>
            <p>Time: {result.start_time.toFixed(2)}s - {result.end_time.toFixed(2)}s</p>
            <p>Similarity: {(result.similarity * 100).toFixed(1)}%</p>
          </div>
        </div>
      ))}
    </div>
  );
}
