export default function TypingIndicator() {
  return (
    <div className="message-row assistant">
      <div className="message-avatar assistant">🤖</div>
      <div className="message-content">
        <div className="typing-indicator">
          <div className="typing-dot" />
          <div className="typing-dot" />
          <div className="typing-dot" />
        </div>
      </div>
    </div>
  )
}
