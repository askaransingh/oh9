import Sidebar from './components/Sidebar';
import ReelCard from './components/ReelCard';
import { Plus, Search, Filter, Video, Music, Sparkles } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { useState } from 'react';

function App() {
  const [showCreateModal, setShowCreateModal] = useState(false);
  const [niche, setNiche] = useState('');
  const [selectedMusic, setSelectedMusic] = useState('trending_lofi');

  const trendingMusic = [
    { id: 'trending_lofi', name: 'Trending Lo-fi', author: 'Lofi Girl', duration: '0:30' },
    { id: 'lush_life', name: 'Lush Life (Remix)', author: 'Zara Larsson', duration: '0:28' },
    { id: 'paparazzi', name: 'Paparazzi (Slowed)', author: 'Lady Gaga', duration: '0:35' },
    { id: 'thousand_miles', name: 'A Thousand Miles', author: 'Vanessa Carlton', duration: '0:30' },
  ];

  const reels = [
    { 
      title: "Why 99% of creators fail in 2024", 
      niche: "Motivation", 
      thumbnail: "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=800&q=80",
      viralScore: 94,
      status: "Ready" as const
    },
    { 
      title: "3 AI Tools that will save you 10 hours", 
      niche: "Tech Tips", 
      thumbnail: "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&q=80",
      viralScore: 88,
      status: "Ready" as const
    },
    { 
      title: "How to travel cheap in Japan", 
      niche: "Travel", 
      thumbnail: "https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?w=800&q=80",
      viralScore: 82,
      status: "Processing" as const
    }
  ];

  return (
    <div className="flex bg-black min-h-screen text-white">
      <Sidebar />
      
      <main className="flex-1 ml-64 p-8">
        <header className="flex justify-between items-center mb-12">
          <div>
            <h2 className="text-4xl font-bold tracking-tight mb-2">My Reels</h2>
            <p className="text-zinc-400">Manage and generate your viral video factory.</p>
          </div>
          <div className="flex gap-4">
            <div className="relative">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-zinc-500" size={18} />
              <input 
                type="text" 
                placeholder="Search reels..."
                className="bg-white/5 border border-white/10 rounded-xl py-2.5 pl-10 pr-4 text-sm focus:outline-none focus:border-violet-500/50 transition-colors"
                style={{ width: '240px' }}
              />
            </div>
            <button 
              onClick={() => setShowCreateModal(true)}
              className="flex items-center gap-2 px-6 py-2.5 bg-violet-600 hover:bg-violet-500 rounded-xl font-bold transition-all shadow-lg shadow-violet-600/20 active:scale-95"
            >
              <Plus size={20} />
              <span>Create New Reel</span>
            </button>
          </div>
        </header>

        <section className="mb-12">
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-xl font-bold">Trending Audio Library</h3>
            <button className="text-violet-400 text-sm font-bold hover:underline">View All</button>
          </div>
          <div className="grid grid-cols-4 gap-4">
            {trendingMusic.map((music) => (
              <div 
                key={music.id}
                onClick={() => setSelectedMusic(music.id)}
                className={`p-4 rounded-2xl border transition-all cursor-pointer ${
                  selectedMusic === music.id 
                    ? 'bg-violet-600/10 border-violet-500' 
                    : 'bg-white/5 border-white/10 hover:border-white/20'
                }`}
              >
                <div className="flex items-center gap-3 mb-3">
                  <div className="w-10 h-10 bg-zinc-800 rounded-lg flex items-center justify-center">
                    <Music size={18} className="text-violet-400" />
                  </div>
                  <div>
                    <h4 className="text-sm font-bold truncate w-32">{music.name}</h4>
                    <p className="text-[10px] text-zinc-500">{music.author}</p>
                  </div>
                </div>
                <div className="flex justify-between items-center text-[10px] text-zinc-400">
                  <span>{music.duration}</span>
                  <span className="bg-emerald-500/10 text-emerald-400 px-2 py-0.5 rounded-full font-bold">TRENDING</span>
                </div>
              </div>
            ))}
          </div>
        </section>

        <section className="mb-8">
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-xl font-bold">Recent Projects</h3>
            <button className="flex items-center gap-2 text-zinc-400 hover:text-white transition-colors text-sm font-medium">
              <Filter size={16} />
              Sort by Viral Score
            </button>
          </div>

          <div className="grid grid-cols-4 gap-6">
            {reels.map((reel, idx) => (
              <ReelCard key={idx} {...reel} />
            ))}
          </div>
        </section>

        <AnimatePresence>
          {showCreateModal && (
            <div className="fixed inset-0 z-50 flex items-center justify-center p-6">
              <motion.div 
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                exit={{ opacity: 0 }}
                onClick={() => setShowCreateModal(false)}
                className="absolute inset-0 bg-black/60 backdrop-blur-md"
              />
              <motion.div 
                initial={{ opacity: 0, scale: 0.9, y: 20 }}
                animate={{ opacity: 1, scale: 1, y: 0 }}
                exit={{ opacity: 0, scale: 0.9, y: 20 }}
                className="relative w-full max-w-lg glass rounded-3xl p-8 border-white/10 shadow-2xl"
              >
                <div className="flex items-center gap-3 mb-8">
                  <div className="w-12 h-12 bg-violet-600 rounded-2xl flex items-center justify-center shadow-lg shadow-violet-600/30">
                    <Sparkles size={24} className="text-white" />
                  </div>
                  <div>
                    <h3 className="text-2xl font-bold tracking-tight">Generate Viral Reel</h3>
                    <p className="text-zinc-400 text-sm">Powered by Advanced AI Intelligence</p>
                  </div>
                </div>

                <div className="space-y-6">
                  <div>
                    <label className="block text-sm font-bold mb-2 uppercase tracking-wider text-zinc-500">Niche / Topic</label>
                    <input 
                      type="text" 
                      placeholder="e.g. Motivational, AI Tips, Travel"
                      value={niche}
                      onChange={(e) => setNiche(e.target.value)}
                      className="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-violet-500 transition-colors"
                    />
                  </div>

                  <div>
                    <label className="block text-sm font-bold mb-2 uppercase tracking-wider text-zinc-500">Selected Sound</label>
                    <div className="flex items-center gap-3 p-3 bg-violet-600/10 border border-violet-500/30 rounded-xl">
                      <Music size={18} className="text-violet-400" />
                      <span className="text-sm font-medium">{trendingMusic.find(m => m.id === selectedMusic)?.name}</span>
                    </div>
                  </div>

                  <button 
                    className="w-full py-4 bg-violet-600 hover:bg-violet-500 text-white rounded-2xl font-bold text-lg shadow-lg shadow-violet-600/30 transition-all hover:-translate-y-1 active:scale-95"
                    onClick={() => {
                      alert(`Generating ${niche} reel with ${selectedMusic}...`);
                      setShowCreateModal(false);
                    }}
                  >
                    Start AI Generation
                  </button>
                </div>
              </motion.div>
            </div>
          )}
        </AnimatePresence>
      </main>
    </div>
  );
}

export default App;
