import React from 'react';
import { MessageSquare, Moon, Sun, Shield, Plus, HardDrive, Cpu } from 'lucide-react';

export default function Sidebar({ darkMode, setDarkMode }) {
  return (
    <div className="w-72 border-r border-slate-800 flex flex-col p-4 bg-slate-900/90 text-slate-200">
      <div className="flex items-center gap-3 mb-6 px-2 py-1">
        <div className="p-2 bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 rounded-xl">
          <Shield className="w-6 h-6" />
        </div>
        <div>
          <h2 className="font-bold text-base tracking-wide text-white">HYBRID_AI</h2>
          <span className="text-[11px] text-emerald-400 font-semibold tracking-wider uppercase">Universal Assistant</span>
        </div>
      </div>

      <button className="w-full flex items-center gap-2.5 px-4 py-3 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white font-medium text-sm transition-all shadow-lg shadow-emerald-950/40 mb-6">
        <Plus className="w-4 h-4" /> New Chat Session
      </button>

      <div className="flex-1 space-y-1.5 overflow-y-auto pr-1">
        <p className="px-3 text-xs font-semibold text-slate-500 uppercase tracking-wider mb-2">Capabilities</p>
        <div className="px-3 py-2 text-xs text-slate-400 space-y-1">
          <div>• PDF / DOCX Summarization</div>
          <div>• Image & OCR Analysis</div>
          <div>• Code, Anatomy & GK Expert</div>
          <div>• Calculator & Unit Converter</div>
          <div>• Voice Input Support</div>
        </div>
      </div>

      <div className="pt-4 border-t border-slate-800 flex items-center justify-between px-2">
        <button onClick={() => setDarkMode(!darkMode)} className="p-2.5 rounded-xl hover:bg-slate-800 text-slate-400 hover:text-white transition-colors">
          {darkMode ? <Sun className="w-5 h-5 text-amber-400" /> : <Moon className="w-5 h-5" />}
        </button>
        <div className="flex items-center gap-1.5 text-xs text-emerald-400 font-medium px-2.5 py-1 bg-emerald-500/10 rounded-full border border-emerald-500/20">
          <Cpu className="w-3.5 h-3.5" /> Local + Gemini
        </div>
      </div>
    </div>
  );
}
