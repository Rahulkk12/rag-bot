import { useState, useCallback, useRef } from 'react'

const API_BASE = '/api'

export function useChat() {
  const [messages, setMessages]       = useState([])
  const [isLoading, setIsLoading]     = useState(false)
  const [pdfLoaded, setPdfLoaded]     = useState(false)
  const [pdfFilenames, setPdfFilenames] = useState([])   // all loaded PDF names
  const [usePdfMode, setUsePdfMode]   = useState(false)

  // Keep a ref to history for the API call (avoids stale closure)
  const historyRef = useRef([])

  /** Append a message to state + history ref */
  const addMessage = useCallback((role, content, extra = {}) => {
    const msg = { id: Date.now() + Math.random(), role, content, timestamp: new Date(), ...extra }
    setMessages(prev => [...prev, msg])
    historyRef.current = [...historyRef.current, { role, content }]
    return msg
  }, [])

  /** Clear conversation */
  const clearChat = useCallback(() => {
    setMessages([])
    historyRef.current = []
  }, [])

  /** Send a message: fire sentiment + chat in parallel */
  const sendMessage = useCallback(async (text) => {
    if (!text.trim() || isLoading) return

    // Optimistically add user message (sentiment pending)
    const userMsgId = Date.now() + Math.random()
    const userMsg = {
      id: userMsgId,
      role: 'user',
      content: text,
      timestamp: new Date(),
      sentiment: null,   // will be filled in
    }
    setMessages(prev => [...prev, userMsg])

    // Keep history for API
    const currentHistory = [...historyRef.current]
    historyRef.current = [...historyRef.current, { role: 'user', content: text }]

    setIsLoading(true)

    // Fire both requests in parallel
    const [sentimentRes, chatRes] = await Promise.allSettled([
      fetch(`${API_BASE}/sentiment`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      }).then(r => r.json()),

      fetch(`${API_BASE}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: text,
          history: currentHistory,
          use_pdf: usePdfMode && pdfLoaded,
        }),
      }).then(r => r.json()),
    ])

    // Patch sentiment onto the user message
    if (sentimentRes.status === 'fulfilled') {
      setMessages(prev =>
        prev.map(m => m.id === userMsgId ? { ...m, sentiment: sentimentRes.value } : m)
      )
    }

    // Add assistant reply
    if (chatRes.status === 'fulfilled') {
      const data = chatRes.value
      const assistantMsg = {
        id: Date.now() + Math.random(),
        role: 'assistant',
        content: data.reply || data.detail || 'Sorry, something went wrong.',
        timestamp: new Date(),
        usedRag: data.used_rag,
        ragChunks: data.rag_source_chunks,
      }
      setMessages(prev => [...prev, assistantMsg])
      historyRef.current = [...historyRef.current, { role: 'assistant', content: data.reply }]
    } else {
      setMessages(prev => [...prev, {
        id: Date.now(),
        role: 'assistant',
        content: '⚠️ Failed to reach the backend. Is the FastAPI server running?',
        timestamp: new Date(),
      }])
    }

    setIsLoading(false)
  }, [isLoading, usePdfMode, pdfLoaded])

  /** Upload one or more PDF files in a single request */
  const uploadPdf = useCallback(async (files) => {
    const formData = new FormData()
    // files can be an array (multi) or a single File
    const fileArray = Array.isArray(files) ? files : [files]
    fileArray.forEach(f => formData.append('files', f))

    const res = await fetch(`${API_BASE}/upload-pdf`, {
      method: 'POST',
      body: formData,
    })
    const data = await res.json()
    if (!res.ok) throw new Error(data.detail || 'Upload failed')

    setPdfFilenames(data.all_filenames || fileArray.map(f => f.name))
    setPdfLoaded(true)
    setUsePdfMode(true)
    return data
  }, [])

  /** Clear the backend PDF index */
  const resetPdf = useCallback(async () => {
    await fetch(`${API_BASE}/pdf-reset`, { method: 'POST' })
    setPdfFilenames([])
    setPdfLoaded(false)
    setUsePdfMode(false)
  }, [])

  return {
    messages,
    isLoading,
    pdfLoaded,
    pdfFilenames,
    usePdfMode,
    setUsePdfMode,
    sendMessage,
    clearChat,
    uploadPdf,
    resetPdf,
  }
}
