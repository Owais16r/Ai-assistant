import React, { useState, useRef } from 'react';
import { Send, Cpu, Bot, User, Sparkles, Upload, Mic, FileText, Image as ImageIcon } from 'lucide-react';

export default function ChatWindow() {
  const [messages, setMessages] = useState([
    { role: 'assistant', content: 'Hello! I am your universal AI assistant. I have built-in knowledge of programming languages, human anatomy, general knowledge, math calculators, and unit converters. You can also upload PDFs, images, or use voice input!' }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [isRecording, setIsRecording] = useState(false);
  const fileInputRef = useRef(null);

  const handleSend = async () => {
    if (!input.trim() || loading) return;
    
    const userMsg = { role: 'user', content: input };
    setMessages(prev => [...prev, userMsg]);
    const currentInput = input;
    setInput('');
    setLoading(true);
    
    try {
      const res = await fetch('http://127.0.0.1:8000/api/v1/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ conversation_id: 1, prompt: currentInput })
      });
      const data = await res.json();
      setMessages(prev => [...prev, { role: 'assistant', content: data.response }]);
    } catch (err) {
      setMessages(prev => [...prev, { role: 'assistant', content: 'Error: Failed to connect to FastAPI backend. Ensure python run.py is running.' }]);
    } finally {
      setLoading(false);
    }
  };

  const handleFileUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append('file', file);

    setMessages(prev => [...prev, { role: 'user', content: `[Uploaded File: ${file.name}]` }]);
    setLoading(true);

    try {
      const res = await fetch('http://127.0.0.1:8000/api/v1/upload', {
        method: 'POST',
        body: formData
      });
      const data = await res.json();
      const reply = data.summary || data.message || 'File processed successfully.';
      setMessages(prev => [...prev, { role: 'assistant', content: reply }]);
    } catch (err) {
      setMessages(prev => [...prev, { role: 'assistant', content: 'Error processing uploaded file.' }]);
    } finally {
      setLoading(false);
    }
  };

  const handleVoiceInput = () => {
    if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
      alert('Speech recognition is not supported in this browser.');
      return;
    }
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    const recognition = new SpeechRecognition();
    recognition.lang = 'en-US';
    
    recognition.onstart = () => setIsRecording(true);
    recognition.onend = () => setIsRecording(false);
    recognition.onresult = (event) => {
      const speechText = event.results[0][0].transcript;
      setInput(speechText);
    };
    recognition.start();
  };

  return (
    <div className="flex-1 flex flex-col h-screen bg-slate-950 text-slate-100">
      <div className="h-16 px-6 border-b border-slate-800 flex items-center justify-between bg-slate-900/50 backdrop-blur">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-emerald-500/10 text-emerald-400 rounded-xl border border-emerald-500/20">
            <Cpu className="w-5 h-5 animate-pulse" />
          </div>
          <div>
            <h1 className="font-semibold text-sm tracking-wide text-slate-200">HYBRID_AI Universal Engine</h1>
            <p className="text-xs text-emerald-400 font-medium flex items-center gap-1.5">
              <span className="w-2 h-2 rounded-full bg-emerald-500 inline-block"></span> Local Models + Gemini Fallback Active
            </p>
          </div>
        </div>
      </div>

      <div className="flex-1 overflow-y-auto p-6 space-y-6">
        {messages.map((m, idx) => (
          <div key={idx} className={`flex items-start gap-4 max-w-4xl mx-auto ${m.role === 'user' ? 'flex-row-reverse' : ''}`}>
            <div className={`w-9 h-9 rounded-xl flex items-center justify-center shrink-0 shadow-lg ${
              m.role === 'user' 
                ? 'bg-gradient-to-tr from-emerald-600 to-teal-500 text-white' 
                : 'bg-gradient-to-tr from-slate-800 to-slate-700 text-emerald-400 border border-slate-700/60'
            }`}>
              {m.role === 'user' ? <User className="w-5 h-5" /> : <Bot className="w-5 h-5" />}
            </div>
            <div className={`flex-1 px-5 py-3.5 rounded-2xl shadow-sm text-sm leading-relaxed whitespace-pre-wrap ${
              m.role === 'user' 
                ? 'bg-emerald-600 text-white rounded-tr-none' 
                : 'bg-slate-900 border border-slate-800 text-slate-200 rounded-tl-none shadow-black/20'
            }`}>
              {m.content}
            </div>
          </div>
        ))}
        {loading && (
          <div className="flex items-start gap-4 max-w-4xl mx-auto">
            <div className="w-9 h-9 rounded-xl bg-slate-800 text-emerald-400 border border-slate-700/60 flex items-center justify-center shrink-0">
              <Bot className="w-5 h-5" />
            </div>
            <div className="px-5 py-3.5 rounded-2xl bg-slate-900 border border-slate-800 text-slate-400 text-sm flex items-center gap-2">
              <Sparkles className="w-4 h-4 animate-spin text-emerald-400" /> Processing query / file...
            </div>
          </div>
        )}
      </div>

      <div className="p-4 bg-slate-950 border-t border-slate-800/80">
        <div className="max-w-4xl mx-auto relative flex items-center gap-2">
          <input 
            type="file" 
            ref={fileInputRef} 
            onChange={handleFileUpload} 
            className="hidden" 
            accept=".pdf,.docx,.txt,.png,.jpg,.jpeg,.mp3,.wav"
          />
          <button 
            onClick={() => fileInputRef.current.click()} 
            title="Upload PDF, Image, or Audio"
            className="p-3 bg-slate-900 hover:bg-slate-800 border border-slate-800 text-slate-400 hover:text-emerald-400 rounded-2xl transition-all"
          >
            <Upload className="w-5 h-5" />
          </button>
          
          <button 
            onClick={handleVoiceInput} 
            title="Voice Input (Speech-to-Text)"
            className={`p-3 border rounded-2xl transition-all ${isRecording ? 'bg-red-600 border-red-500 text-white animate-pulse' : 'bg-slate-900 hover:bg-slate-800 border-slate-800 text-slate-400 hover:text-emerald-400'}`}
          >
            <Mic className="w-5 h-5" />
          </button>

          <input 
            type="text" 
            value={input} 
            onChange={e => setInput(e.target.value)}
            onKeyDown={e => e.key === 'Enter' && handleSend()}
            placeholder="Ask about coding, anatomy, GK, math, or upload files..." 
            className="flex-1 bg-slate-900 border border-slate-800 rounded-2xl pl-5 pr-14 py-4 text-slate-100 placeholder-slate-500 focus:outline-none focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 transition-all text-sm shadow-inner"
          />
          <button 
            onClick={handleSend} 
            disabled={!input.trim() || loading}
            className="absolute right-3 p-2.5 bg-emerald-600 hover:bg-emerald-500 disabled:opacity-40 text-white rounded-xl transition-all shadow-md flex items-center justify-center"
          >
            <Send className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
}
