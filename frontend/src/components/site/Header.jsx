import { useState, useEffect } from "react";
import { Menu, X } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";
import { NAV } from "@/data/content";
import { scrollToId } from "@/lib/scroll";

export const Header = () => {
  const [open, setOpen] = useState(false);
  const [solid, setSolid] = useState(false);
  useEffect(() => {
    const on = () => setSolid(window.scrollY > 40);
    window.addEventListener("scroll", on, { passive: true });
    return () => window.removeEventListener("scroll", on);
  }, []);
  const go = (id) => { setOpen(false); scrollToId(id); };

  return (
    <header data-testid="site-header" className={`fixed top-0 inset-x-0 z-50 transition-colors duration-300 ${solid ? "bg-[#07080E]/80 backdrop-blur-xl border-b border-white/5" : ""}`}>
      <div className="max-w-[1400px] mx-auto px-5 md:px-10 h-[72px] flex items-center justify-between">
        <button data-testid="header-logo" onClick={() => window.scrollTo({ top: 0, behavior: "smooth" })} className="shrink-0">
          <img src="/brand/logo.png" alt="ZoopUp" className="h-9 md:h-10 w-auto" />
        </button>
        <nav className="hidden lg:flex items-center gap-8">
          {NAV.map((n) => (
            <button key={n.id} data-testid={`nav-${n.id}`} onClick={() => go(n.id)} className="text-sm font-semibold text-slate-200 hover:text-[#FFEF00] transition-colors">
              {n.label}
            </button>
          ))}
        </nav>
        <div className="flex items-center gap-3">
          <button data-testid="header-book-now" onClick={() => go("book")} className="btn-zoop rounded-full px-5 py-2.5 text-sm font-bold font-display">Book Now</button>
          <button data-testid="mobile-menu-toggle" onClick={() => setOpen(!open)} className="lg:hidden p-2 text-white" aria-label="Menu">
            {open ? <X size={24} /> : <Menu size={24} />}
          </button>
        </div>
      </div>
      <AnimatePresence>
        {open && (
          <motion.nav initial={{ opacity: 0, y: -10 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -10 }} className="lg:hidden bg-[#07080E]/95 backdrop-blur-xl border-b border-white/10 px-5 pb-6" data-testid="mobile-menu">
            {NAV.map((n) => (
              <button key={n.id} data-testid={`mobile-nav-${n.id}`} onClick={() => go(n.id)} className="block w-full text-left py-3 font-display text-2xl font-extrabold text-white hover:text-[#FFEF00]">
                {n.label}
              </button>
            ))}
          </motion.nav>
        )}
      </AnimatePresence>
    </header>
  );
};
