import React from 'react';
import { Play, Share2, BarChart3, TrendingUp } from 'lucide-react';
import { motion } from 'framer-motion';

interface ReelCardProps {
  title: string;
  niche: string;
  thumbnail: string;
  viralScore: number;
  status: 'Ready' | 'Processing';
}

const ReelCard = ({ title, niche, thumbnail, viralScore, status }: ReelCardProps) => {
  return (
    <motion.div 
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      className="group glass rounded-2xl overflow-hidden border-white/5 hover:border-violet-500/30 transition-all duration-300"
    >
      <div className="relative aspect-[9/16] bg-zinc-900 overflow-hidden">
        <img 
          src={thumbnail} 
          alt={title} 
          className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700" 
        />
        <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-transparent opacity-60" />
        
        <div className="absolute top-4 left-4">
          <div className="flex items-center gap-1.5 px-3 py-1.5 bg-black/40 backdrop-blur-md rounded-full border border-white/10">
            <TrendingUp size={12} className="text-emerald-400" />
            <span className="text-[10px] font-bold text-white uppercase tracking-wider">{viralScore}% Viral Potential</span>
          </div>
        </div>

        <button className="absolute inset-0 m-auto w-14 h-14 bg-white/10 backdrop-blur-lg border border-white/20 rounded-full flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-300 scale-95 group-hover:scale-100">
          <Play size={24} fill="white" className="ml-1" />
        </button>

        <div className="absolute bottom-4 left-4 right-4 text-white">
          <p className="text-[10px] font-bold uppercase tracking-wider text-violet-400 mb-1">{niche}</p>
          <h3 className="font-semibold text-sm line-clamp-2 leading-tight">{title}</h3>
        </div>
      </div>

      <div className="p-4 flex items-center justify-between bg-white/[0.02]">
        <div className="flex items-center gap-4">
          <button className="text-zinc-400 hover:text-white transition-colors">
            <Share2 size={18} />
          </button>
          <button className="text-zinc-400 hover:text-white transition-colors">
            <BarChart3 size={18} />
          </button>
        </div>
        <div className={`text-[10px] font-bold px-2 py-1 rounded-md ${
          status === 'Ready' ? 'bg-emerald-500/10 text-emerald-400' : 'bg-orange-500/10 text-orange-400'
        }`}>
          {status.toUpperCase()}
        </div>
      </div>
    </motion.div>
  );
};

export default ReelCard;
