import PDFUploader from './PDFUploader'

const TECH_STACK = [
  { icon: '⚡', name: 'Groq + Llama 3.1', desc: 'Ultra-fast LLM Inference', dot: true },
  { icon: '💬', name: 'DistilBERT', desc: 'Sentiment Analysis', dot: true },
  { icon: '🔍', name: 'FAISS + MiniLM', desc: 'PDF RAG Retrieval', dot: true },
  { icon: '⚡', name: 'FastAPI', desc: 'Python REST Backend', dot: true },
  { icon: '⚛️', name: 'React + Vite', desc: 'Frontend Interface', dot: true },
]

export default function Sidebar({ pdfLoaded, pdfFilenames = [], onUpload, onClear, onPdfReset }) {
  return (
    <aside className="sidebar">
      {/* Brand */}
      <div className="sidebar-brand">
        <div className="sidebar-logo">🧠</div>
        <div>
          <div className="sidebar-title">NeuraChat</div>
          <div className="sidebar-subtitle">ML College Project</div>
        </div>
      </div>

      <div className="sidebar-divider" />

      {/* Tech Stack */}
      <p className="sidebar-section-label">Powered By</p>
      <div className="tech-stack">
        {TECH_STACK.map((t) => (
          <div key={t.name} className="tech-badge">
            <span className="tech-badge-icon">{t.icon}</span>
            <div className="tech-badge-info">
              <div className="tech-badge-name">{t.name}</div>
              <div className="tech-badge-desc">{t.desc}</div>
            </div>
            {t.dot && <span className="tech-badge-dot" />}
          </div>
        ))}
      </div>

      <div className="sidebar-divider" />

      {/* PDF Section */}
      <p className="sidebar-section-label">PDF Document Q&amp;A</p>
      <div className="pdf-section">

        {/* Loaded files list */}
        {pdfFilenames.length > 0 && (
          <div className="pdf-loaded-list">
            {pdfFilenames.map((name) => (
              <div key={name} className="pdf-status-pill">
                <span className="pdf-status-icon">✅</span>
                <span className="pdf-status-name" title={name}>{name}</span>
              </div>
            ))}
            <button
              id="pdf-reset-btn"
              className="btn-pdf-reset"
              onClick={onPdfReset}
              title="Remove all PDFs from the index"
            >
              🗑 Clear PDFs
            </button>
          </div>
        )}

        <PDFUploader onUpload={onUpload} />
      </div>

      <div className="sidebar-divider" />

      {/* Clear chat */}
      <button id="clear-chat-btn" className="btn-clear" onClick={onClear}>
        🗑 Clear Chat
      </button>
    </aside>
  )
}
