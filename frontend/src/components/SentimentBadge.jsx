export default function SentimentBadge({ sentiment }) {
  if (!sentiment) return null

  const { label, score, emoji } = sentiment
  const pct = Math.round(score * 100)

  return (
    <span className={`sentiment-badge ${label}`}>
      <span className="sentiment-emoji">{emoji}</span>
      {label === 'POSITIVE' ? 'Positive' : label === 'NEGATIVE' ? 'Negative' : 'Neutral'}
      <span className="sentiment-score">{pct}%</span>
    </span>
  )
}
