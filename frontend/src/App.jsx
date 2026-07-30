import React, { useState } from 'react';
import ChatWindow from './components/ChatWindow';
import Sidebar from './components/Sidebar';

export default function App() {
  const [darkMode, setDarkMode] = useState(true);

  return (
    <div className={darkMode ? 'dark h-screen flex bg-slate-950 text-slate-100' : 'h-screen flex bg-white text-slate-900'}>
      <Sidebar darkMode={darkMode} setDarkMode={setDarkMode} />
      <div className="flex-1 flex flex-col">
        <ChatWindow />
      </div>
    </div>
  );
}
