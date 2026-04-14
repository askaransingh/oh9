import React from 'react';
import { LayoutDashboard, Video, FileText, Settings, Sparkles, Zap } from 'lucide-react';

const Sidebar = () => {
  const menuItems = [
    { icon: LayoutDashboard, label: 'Dashboard', active: true },
    { icon: Video, label: 'My Reels', active: false },
    { icon: FileText, label: 'Scripts', active: false },
    { icon: Settings, label: 'Settings', active: false },
  ];

  return (
    <div className="w-64 h-screen glass border-r border-white/5 flex flex-col p-6 fixed left-0 top-0">
      <div className="flex items-center gap-3 mb-12">
        <div className="w-10 h-10 bg-gradient-to-br from-violet-500 to-fuchsia-500 rounded-xl flex items-center justify-center shadow-lg shadow-violet-500/20">
          <Zap size={20} color="white" fill="white" />
        </div>
        <h1 className="text-xl font-bold tracking-tight">ViralPro</h1>
      </div>

      <nav className="flex-1 space-y-2">
        {menuItems.map((item) => (
          <button
            key={item.label}
            className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl transition-all duration-200 ${
              item.active 
                ? 'bg-white/10 text-white' 
                : 'text-zinc-400 hover:text-white hover:bg-white/5'
            }`}
          >
            <item.icon size={20} />
            <span className="font-medium">{item.label}</span>
          </button>
        ))}
      </nav>

      <div className="mt-auto glass rounded-2xl p-5 border-white/5 bg-gradient-to-br from-violet-600/10 to-transparent">
        <div className="flex items-center gap-2 text-violet-400 mb-2">
          <Sparkles size={16} />
          <span className="text-xs font-bold uppercase tracking-wider">Pro Plan</span>
        </div>
        <p className="text-zinc-400 text-sm mb-4">Unlock unlimited AI generations and 4K exports.</p>
        <button className="w-full py-2 bg-violet-600 hover:bg-violet-500 text-white rounded-lg text-sm font-semibold transition-colors">
          Upgrade Now
        </button>
      </div>
    </div>
  );
};

export default Sidebar;
