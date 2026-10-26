import { Link } from "react-router-dom";
import { NAV } from "@/data/content";
import { scrollToId } from "@/lib/scroll";

export const Footer = () => (
  <footer data-testid="site-footer" className="relative pt-24 pb-10 border-t border-white/10 overflow-hidden">
    <div className="max-w-[1400px] mx-auto px-5 md:px-10">
      <div className="grid md:grid-cols-12 gap-10">
        <div className="md:col-span-6">
          <img src="/brand/logo.png" alt="ZoopUp" className="h-16 md:h-20 w-auto" />
          <p className="mt-6 text-slate-300 max-w-sm">Bowling, arcade, VR, redemption games, dining & parties — all at ZoopUp.</p>
        </div>
        <div className="md:col-span-3">
          <p className="font-mono text-xs uppercase tracking-[0.25em] text-slate-400 mb-4">Explore</p>
          {NAV.map((n) => (
            <button key={n.id} data-testid={`footer-nav-${n.id}`} onClick={() => scrollToId(n.id)} className="block py-1.5 text-slate-200 hover:text-[#FFEF00] transition-colors">{n.label}</button>
          ))}
        </div>
        <div className="md:col-span-3">
          <p className="font-mono text-xs uppercase tracking-[0.25em] text-slate-400 mb-4">Contact</p>
          <p className="text-slate-200 py-1.5">www.zoopup.in</p>
          <p className="text-slate-200 py-1.5">[Contact email]</p>
          <p className="text-slate-200 py-1.5">[Contact phone]</p>
          <p className="text-slate-200 py-1.5">[Instagram handle]</p>
        </div>
      </div>
      <p aria-hidden className="mt-16 font-display font-black text-[22vw] leading-[0.8] text-transparent select-none" style={{ WebkitTextStroke: "1px rgba(255,239,0,0.25)" }}>ZOOPUP</p>
      <div className="mt-8 flex flex-col sm:flex-row justify-between gap-3 text-xs text-slate-400">
        <p>© {new Date().getFullYear()} ZoopUp. All rights reserved.</p>
        <Link to="/admin" data-testid="footer-admin-link" className="hover:text-white">Staff login</Link>
      </div>
    </div>
  </footer>
);
