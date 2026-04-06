type Candle = [string, number, number, number, number, number];

type Props = {
  candles: Candle[];
};

export function OhlcChart({ candles }: Props) {
  if (candles.length === 0) {
    return <p className="empty-state">No OHLC data available for this symbol.</p>;
  }

  const closes = candles.map((candle) => candle[4]);
  const min = Math.min(...closes);
  const max = Math.max(...closes);
  const width = 640;
  const height = 260;
  const padding = 24;
  const range = max - min || 1;

  const points = closes
    .map((price, index) => {
      const x = padding + (index * (width - padding * 2)) / Math.max(closes.length - 1, 1);
      const y = height - padding - ((price - min) / range) * (height - padding * 2);
      return `${x},${y}`;
    })
    .join(" ");

  const latest = candles[candles.length - 1];

  return (
    <div className="chart-shell">
      <div className="chart-meta">
        <div>
          <span className="label">Latest Close</span>
          <strong>{latest[4]}</strong>
        </div>
        <div>
          <span className="label">Latest High</span>
          <strong>{latest[2]}</strong>
        </div>
        <div>
          <span className="label">Latest Low</span>
          <strong>{latest[3]}</strong>
        </div>
      </div>
      <svg viewBox={`0 0 ${width} ${height}`} className="chart-svg" role="img" aria-label="OHLC close trend chart">
        <rect x="0" y="0" width={width} height={height} rx="18" className="chart-bg" />
        <polyline fill="none" stroke="currentColor" strokeWidth="4" points={points} className="chart-line" />
      </svg>
    </div>
  );
}
