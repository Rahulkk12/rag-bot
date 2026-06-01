import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import SentimentBadge from './SentimentBadge'

function formatTime(date) {
  return new Date(date).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
}

export default function MessageBubble({ message }) {
  const { role, content, timestamp, sentiment, usedRag } = message
  const isUser = role === 'user'

  return (
    <div className={`message-row ${role}`}>
      <div className={`message-avatar ${role}`}>
        {isUser ? '👤' : '🤖'}
      </div>

      <div className="message-content">
        <div className={`message-bubble ${role}`}>
          {isUser ? (
            content
          ) : (
            <ReactMarkdown remarkPlugins={[remarkGfm]}>
              {content}
            </ReactMarkdown>
          )}
        </div>

        {/* Sentiment badge — user messages only */}
        {isUser && <SentimentBadge sentiment={sentiment} />}

        {/* RAG source badge — assistant messages */}
        {!isUser && usedRag && (
          <span className="rag-badge">📄 Answer from your PDF</span>
        )}

        <span className="message-time">{formatTime(timestamp)}</span>
      </div>
    </div>
  )
}
