import { useEffect, useRef, useState, useCallback } from 'react'
import MessageBubble from './MessageBubble'
import TypingIndicator from './TypingIndicator'

const STARTER_CHIPS = [
  'What can you do?',
  'Explain RAG in simple terms',
  'What is DistilBERT?',
  'Write a Python hello world',
  'Explain the transformer architecture',
]

export default function ChatWindow({
  messages,
  isLoading,
  pdfLoaded,
  usePdfMode,
  setUsePdfMode,
  onSend,
}) {
  const listRef    = useRef(null)
  const inputRef   = useRef(null)
  const [draft, setDraft] = useState('')

  // Auto-scroll to bottom on new messages
  useEffect(() => {
    if (listRef.current) {
      listRef.current.scrollTop = listRef.current.scrollHeight
    }
  }, [messages, isLoading])

  // Auto-grow textarea
  const handleInput = (e) => {
    setDraft(e.target.value)
    e.target.style.height = 'auto'
    e.target.style.height = Math.min(e.target.scrollHeight, 140) + 'px'
  }

  const submit = useCallback(() => {
    const text = draft.trim()
    if (!text || isLoading) return
    onSend(text)
    setDraft('')
    if (inputRef.current) {
      inputRef.current.style.height = 'auto'
      inputRef.current.focus()
    }
  }, [draft, isLoading, onSend])

  const onKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      submit()
    }
  }

  const sendChip = (text) => {
    onSend(text)
    if (inputRef.current) inputRef.current.focus()
  }

  const isEmpty = messages.length === 0

  return (
    <main className="chat-window">
      {/* Header */}
      <header className="chat-header">
        <div className="chat-header-left">
          <div className="chat-header-avatar">🤖</div>
          <div>
            <div className="chat-header-title">NeuraChat</div>
            <div className="chat-header-sub">
              <span className="online-dot" />
              Online · Groq Llama 3.1 · DistilBERT · FAISS RAG
            </div>
          </div>
        </div>
        {pdfLoaded && (
          <div className="pdf-mode-badge">
            📄 PDF Mode {usePdfMode ? 'ON' : 'OFF'}
          </div>
        )}
      </header>

      {/* Message list */}
      <div className="message-list" ref={listRef}>
        {isEmpty ? (
          <div className="welcome-screen">
            <div className="welcome-icon">🧠</div>
            <h1 className="welcome-title">Welcome to NeuraChat</h1>
            <p className="welcome-desc">
              Your AI assistant powered by <strong>Claude</strong>,{' '}
              <strong>DistilBERT</strong> sentiment analysis, and{' '}
              <strong>FAISS</strong> PDF retrieval. Ask me anything!
            </p>
            <div className="welcome-chips">
              {STARTER_CHIPS.map((chip) => (
                <button
                  key={chip}
                  className="welcome-chip"
                  onClick={() => sendChip(chip)}
                >
                  {chip}
                </button>
              ))}
            </div>
          </div>
        ) : (
          messages.map((msg) => <MessageBubble key={msg.id} message={msg} />)
        )}

        {isLoading && <TypingIndicator />}
      </div>

      {/* Input bar */}
      <div className="input-bar">
        <div className="input-row">
          <textarea
            id="message-input"
            ref={inputRef}
            className="message-textarea"
            placeholder="Ask anything… (Shift+Enter for newline)"
            value={draft}
            onChange={handleInput}
            onKeyDown={onKeyDown}
            rows={1}
          />
          <div className="input-actions">
            {/* PDF mode toggle */}
            <button
              id="pdf-mode-toggle"
              className={`pdf-toggle-btn ${usePdfMode ? 'active' : ''}`}
              onClick={() => setUsePdfMode(v => !v)}
              disabled={!pdfLoaded}
              title={pdfLoaded ? 'Toggle PDF Q&A mode' : 'Upload a PDF first'}
            >
              📄
            </button>
            <button
              id="send-message-btn"
              className="send-btn"
              onClick={submit}
              disabled={!draft.trim() || isLoading}
            >
              ➤
            </button>
          </div>
        </div>
        <div className="input-hint">
          <span>Press <kbd>Enter</kbd> to send · <kbd>Shift+Enter</kbd> for newline</span>
          {usePdfMode && pdfLoaded && (
            <span style={{ color: 'var(--text-accent)' }}>📄 PDF mode active</span>
          )}
        </div>
      </div>
    </main>
  )
}
