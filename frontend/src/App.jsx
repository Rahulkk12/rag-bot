import './index.css'
import { useChat } from './hooks/useChat'
import Sidebar from './components/Sidebar'
import ChatWindow from './components/ChatWindow'

export default function App() {
  const {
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
  } = useChat()

  return (
    <div className="app">
      <Sidebar
        pdfLoaded={pdfLoaded}
        pdfFilenames={pdfFilenames}
        onUpload={uploadPdf}
        onClear={clearChat}
        onPdfReset={resetPdf}
      />
      <ChatWindow
        messages={messages}
        isLoading={isLoading}
        pdfLoaded={pdfLoaded}
        usePdfMode={usePdfMode}
        setUsePdfMode={setUsePdfMode}
        onSend={sendMessage}
      />
    </div>
  )
}
