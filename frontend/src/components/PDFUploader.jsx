import { useState, useCallback } from 'react'

export default function PDFUploader({ onUpload }) {
  const [dragging, setDragging]     = useState(false)
  const [uploading, setUploading]   = useState(false)
  const [queue, setQueue]           = useState([])   // { name, status: 'pending'|'done'|'error', msg }
  const [error, setError]           = useState('')

  const handleFiles = useCallback(async (fileList) => {
    const files = Array.from(fileList).filter(f => f.name.toLowerCase().endsWith('.pdf'))
    const nonPdf = Array.from(fileList).filter(f => !f.name.toLowerCase().endsWith('.pdf'))

    if (nonPdf.length) {
      setError(`Only PDF files are allowed. Skipped: ${nonPdf.map(f => f.name).join(', ')}`)
    } else {
      setError('')
    }

    if (!files.length) return

    // Initialise queue display
    setQueue(files.map(f => ({ name: f.name, status: 'pending', msg: '' })))
    setUploading(true)

    try {
      const result = await onUpload(files)

      // Map per-file results back
      setQueue(files.map(f => {
        const found = result?.files?.find(r => r.filename === f.name)
        const errMsg = result?.errors?.find(e => e.startsWith(`'${f.name}'`))
        if (found)  return { name: f.name, status: 'done',  msg: `${found.chunks_indexed} chunks` }
        if (errMsg) return { name: f.name, status: 'error', msg: errMsg }
        return       { name: f.name, status: 'error', msg: 'Unknown error' }
      }))
    } catch (err) {
      setError(err.message || 'Upload failed.')
      setQueue(q => q.map(f => ({ ...f, status: 'error', msg: err.message })))
    } finally {
      setUploading(false)
    }
  }, [onUpload])

  const onDrop = useCallback((e) => {
    e.preventDefault()
    setDragging(false)
    handleFiles(e.dataTransfer.files)
  }, [handleFiles])

  const onInputChange = (e) => {
    handleFiles(e.target.files)
    e.target.value = ''   // allow re-selecting same files
  }

  const clearQueue = () => setQueue([])

  return (
    <>
      {/* Drop zone */}
      <div
        className={`pdf-drop-zone ${dragging ? 'dragging' : ''} ${uploading ? 'uploading' : ''}`}
        onDragOver={(e) => { e.preventDefault(); setDragging(true) }}
        onDragLeave={() => setDragging(false)}
        onDrop={onDrop}
      >
        <input
          id="pdf-file-input"
          type="file"
          accept=".pdf"
          multiple
          onChange={onInputChange}
          disabled={uploading}
        />
        <span className="pdf-drop-icon">{uploading ? '⏳' : '📄'}</span>
        <p className="pdf-drop-text">
          {uploading
            ? <strong>Indexing…</strong>
            : <><strong>Drop PDFs</strong> here<br />or click to browse (multi-select OK)</>
          }
        </p>
      </div>

      {/* File queue */}
      {queue.length > 0 && (
        <ul className="pdf-queue">
          {queue.map((f) => (
            <li key={f.name} className={`pdf-queue-item ${f.status}`}>
              <span className="pdf-queue-icon">
                {f.status === 'pending' ? '⏳'
                  : f.status === 'done'  ? '✅'
                  : '❌'}
              </span>
              <span className="pdf-queue-name" title={f.name}>{f.name}</span>
              {f.msg && <span className="pdf-queue-msg">{f.msg}</span>}
            </li>
          ))}
          {!uploading && (
            <button className="pdf-queue-clear" onClick={clearQueue}>✕ Clear</button>
          )}
        </ul>
      )}

      {error && <p className="pdf-upload-error">⚠ {error}</p>}
    </>
  )
}
