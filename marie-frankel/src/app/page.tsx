"use client";
import { useState, useEffect, useRef } from "react";
import { motion, useInView } from "framer-motion";

/* ─── Reveal animation wrapper ──────────────────────────────── */
function Reveal({ children, delay = 0, className = "" }: { children: React.ReactNode; delay?: number; className?: string }) {
  const ref = useRef(null);
  const inView = useInView(ref, { once: true, margin: "-80px" });
  return (
    <motion.div ref={ref} initial={{ opacity: 0, y: 40 }} animate={inView ? { opacity: 1, y: 0 } : {}} transition={{ duration: 1, delay, ease: [0.25, 0.4, 0.25, 1] }} className={className}>
      {children}
    </motion.div>
  );
}

/* ─── Real images from mariefrankel.com ─────────────────────── */
const IMG = {
  logo: "https://mariefrankel.com/wp-content/uploads/2021/07/Marie-Frankel-WHITE.png",
  hero: "https://mariefrankel.com/wp-content/uploads/2021/07/MarieFrankel_WIldHorses.jpg",
  about: "https://mariefrankel.com/wp-content/uploads/2021/07/MarieFrankel2.jpg",
  horsesColor: "https://mariefrankel.com/wp-content/uploads/2020/09/HS202024_Running-Wild.jpg",
  horsesMono: "https://mariefrankel.com/wp-content/uploads/2020/09/MCHS2026_Running-Wild-BW.jpg",
  herdColor: "https://mariefrankel.com/wp-content/uploads/2020/09/TH20201_African-Dusk.jpg",
  herdMono: "https://mariefrankel.com/wp-content/uploads/2020/09/MCTH2013_The-Elephant-Herd-BW.jpg",
  quoteBreak: "https://mariefrankel.com/wp-content/uploads/2021/07/marie-frankel-award-winning-photographer-warrior-spirit.-elephant.jpg",
};

/* ─── Data ──────────────────────────────────────────────────── */
const COLLECTIONS = [
  { title: "Horses of The Sea", desc: "Powerful, graceful, untamed — captured where land meets ocean.", img: IMG.horsesColor, link: "https://mariefrankel.com/horses-of-the-sea-2/" },
  { title: "Horses of The Sea — Monochrome", desc: "The raw beauty of equine motion, stripped to light and shadow.", img: IMG.horsesMono, link: "https://mariefrankel.com/horses-of-the-sea-monochrome/" },
  { title: "The Herd", desc: "Africa's gentle giants — elephants in their natural majesty.", img: IMG.herdColor, link: "https://mariefrankel.com/the-herd-gallery/" },
  { title: "The Herd — Monochrome", desc: "Timeless portraits of the wild, rendered in dramatic black and white.", img: IMG.herdMono, link: "https://mariefrankel.com/the-herd-monochrome/" },
];

const MASTERCLASSES = [
  { title: "Consultation", duration: "1 Hour", desc: "A one-on-one conversation about your photographic goals and creative direction.", icon: "💬" },
  { title: "Online Tutorial", duration: "2 Hours", desc: "Focused skill development session covering techniques, composition, and artistic vision.", icon: "📷" },
  { title: "Online Mentoring", duration: "5 Hours", desc: "Deep mentorship covering portfolio development, brand identity, and marketing strategy.", icon: "🎯" },
  { title: "Personalised Masterclass", duration: "10 Hours", desc: "The complete transformation — from defining your vision to building a professional photography career.", icon: "✨" },
];

const SKILLS = [
  "Finding your unique artistic voice",
  "Fine art photography techniques",
  "Portfolio development & curation",
  "Artistic brand development",
  "Marketing & social media strategy",
  "Website design & presentation",
];

const BLOG_POSTS = [
  { title: "Tips for Improving Your Wildlife Photography", date: "November 2023", link: "https://mariefrankel.com/tips-for-improving-your-wildlife-photography/" },
  { title: "Wildlife Photography Tips for Absolute Beginners", date: "February 2023", link: "https://mariefrankel.com/wildlife-photography-tips-for-beginners/" },
  { title: "The 5 Best Places to Photograph Wildlife in South Africa", date: "February 2023", link: "https://mariefrankel.com/5-best-places-to-photograph-wildlife-sa/" },
];

/* ─── Main Page ─────────────────────────────────────────────── */
export default function Home() {
  const [scrolled, setScrolled] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);

  useEffect(() => {
    const h = () => setScrolled(window.scrollY > 50);
    window.addEventListener("scroll", h);
    return () => window.removeEventListener("scroll", h);
  }, []);

  // Lock body scroll when mobile menu is open
  useEffect(() => {
    document.body.style.overflow = menuOpen ? "hidden" : "";
    return () => { document.body.style.overflow = ""; };
  }, [menuOpen]);

  const closeMenu = () => setMenuOpen(false);

  return (
    <div>

      {/* ═══ MOBILE MENU OVERLAY ═══ */}
      <div className={`mobile-menu ${menuOpen ? "open" : ""}`}>
        <a href="#about" onClick={closeMenu}>About</a>
        <a href="#gallery" onClick={closeMenu}>Gallery</a>
        <a href="#masterclasses" onClick={closeMenu}>Masterclasses</a>
        <a href="#contact" onClick={closeMenu}>Contact</a>
      </div>

      {/* ═══ NAV ═══ */}
      <motion.nav style={{
        position: "fixed", top: 0, left: 0, right: 0, zIndex: 100,
        padding: scrolled ? "12px 0" : "20px 0",
        background: scrolled ? "rgba(10,10,10,0.95)" : "transparent",
        backdropFilter: scrolled ? "blur(20px)" : "none",
        borderBottom: scrolled ? "1px solid var(--border)" : "none",
        transition: "all 0.4s ease",
      }}>
        <div className="container" style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <motion.a href="/" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 1 }} style={{ zIndex: 200 }}>
            <img src={IMG.logo} alt="Marie Frankel" style={{ height: scrolled ? 28 : 36, transition: "height 0.4s ease" }} />
          </motion.a>
          {/* Desktop nav */}
          <motion.div className="nav-links" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 1 }}>
            <a href="#about" style={{ color: "var(--text-muted)", transition: "color 0.3s" }}>About</a>
            <a href="#gallery" style={{ color: "var(--text-muted)", transition: "color 0.3s" }}>Gallery</a>
            <a href="#masterclasses" style={{ color: "var(--text-muted)", transition: "color 0.3s" }}>Masterclasses</a>
            <a href="#contact" style={{ color: "var(--text-muted)", transition: "color 0.3s" }}>Contact</a>
          </motion.div>
          {/* Mobile hamburger */}
          <button className={`hamburger ${menuOpen ? "open" : ""}`} onClick={() => setMenuOpen(!menuOpen)} aria-label="Toggle menu">
            <span /><span /><span />
          </button>
        </div>
      </motion.nav>

      {/* ═══ HERO ═══ */}
      <section style={{ minHeight: "100vh", display: "flex", alignItems: "center", justifyContent: "center", position: "relative", overflow: "hidden" }}>
        <div style={{ position: "absolute", inset: 0, backgroundImage: `url(${IMG.hero})`, backgroundSize: "cover", backgroundPosition: "center", filter: "brightness(0.35)" }} />
        <div style={{ position: "absolute", inset: 0, background: "linear-gradient(to bottom, rgba(10,10,10,0.3), rgba(10,10,10,0.8))" }} />
        <div style={{ position: "relative", textAlign: "center", padding: "0 24px" }}>
          <motion.p initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 1, delay: 0.3 }} style={{ fontSize: "clamp(11px, 2.5vw, 13px)", letterSpacing: 4, textTransform: "uppercase", color: "var(--gold)", marginBottom: 24 }}>
            Award-Winning Fine Art Photographer
          </motion.p>
          <motion.h1 initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 1.2, delay: 0.5 }} style={{ fontSize: "clamp(3rem, 8vw, 7rem)", fontWeight: 400, lineHeight: 1.05, letterSpacing: -2, marginBottom: 24 }}>
            Marie<br />Frankel
          </motion.h1>
          <motion.p initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 1, delay: 0.8 }} style={{ fontSize: "clamp(14px, 3vw, 16px)", color: "var(--text-muted)", maxWidth: 500, margin: "0 auto 48px", lineHeight: 1.8, fontStyle: "italic" }}>
            A journey of light, color, and movement — capturing the harmony between nature and art across three continents.
          </motion.p>
          <motion.a href="#gallery" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 1, delay: 1.2 }} style={{ display: "inline-block", padding: "14px 40px", border: "1px solid var(--gold)", color: "var(--gold)", fontSize: 12, letterSpacing: 3, textTransform: "uppercase", transition: "all 0.3s" }}>
            Explore the Work
          </motion.a>
        </div>
        {/* Scroll indicator */}
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 0.5 }} transition={{ duration: 1, delay: 2 }} style={{ position: "absolute", bottom: 40, left: "50%", transform: "translateX(-50%)", display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
          <span style={{ fontSize: 10, letterSpacing: 3, textTransform: "uppercase", color: "var(--text-muted)" }}>Scroll</span>
          <div style={{ width: 1, height: 40, background: "linear-gradient(to bottom, var(--gold), transparent)" }} />
        </motion.div>
      </section>

      {/* ═══ AWARDS BAR ═══ */}
      <section style={{ padding: "60px 0", background: "var(--bg-card)", borderBottom: "1px solid var(--border)" }}>
        <div className="container">
          <Reveal>
            <div style={{ textAlign: "center", marginBottom: 32 }}>
              <p style={{ fontSize: 11, letterSpacing: 4, textTransform: "uppercase", color: "var(--gold)", marginBottom: 8 }}>Award-Winning Excellence</p>
              <h3 style={{ fontSize: "clamp(1.2rem, 2.5vw, 1.6rem)", letterSpacing: 0.5, color: "var(--text)" }}>
                Internationally Recognised Fine Art Photographer
              </h3>
            </div>
          </Reveal>
          <Reveal delay={0.15}>
            <div className="awards-row" style={{ display: "flex", justifyContent: "center", alignItems: "center", gap: "clamp(24px, 5vw, 60px)", flexWrap: "wrap" }}>
              {/* reFocus Awards */}
              <a href="https://www.refocus-awards.com" target="_blank" rel="noopener noreferrer" style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 12, textDecoration: "none", transition: "opacity 0.3s", opacity: 0.85 }} onMouseEnter={e => (e.currentTarget.style.opacity = "1")} onMouseLeave={e => (e.currentTarget.style.opacity = "0.85")}>
                <div style={{ width: 80, height: 80, borderRadius: "50%", border: "1px solid var(--gold)", display: "flex", alignItems: "center", justifyContent: "center", background: "rgba(201,169,110,0.08)" }}>
                  <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="var(--gold)" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                    <circle cx="12" cy="8" r="6" />
                    <path d="M8.21 13.89L7 23l5-3 5 3-1.21-9.12" />
                    <path d="M12 2v2" />
                    <path d="M12 8l1.5-1 1.5 1" />
                  </svg>
                </div>
                <div style={{ textAlign: "center" }}>
                  <p style={{ fontSize: 13, fontWeight: 500, color: "var(--text)", letterSpacing: 0.5 }}>reFocus Awards</p>
                  <p style={{ fontSize: 11, color: "var(--gold)", letterSpacing: 1, textTransform: "uppercase", marginTop: 2 }}>Winner</p>
                </div>
              </a>

              {/* Divider */}
              <div style={{ width: 1, height: 60, background: "var(--border)", flexShrink: 0 }} className="award-divider" />

              {/* Multi-Award Winner badge */}
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 12 }}>
                <div style={{ width: 80, height: 80, borderRadius: "50%", border: "1px solid var(--gold)", display: "flex", alignItems: "center", justifyContent: "center", background: "rgba(201,169,110,0.08)" }}>
                  <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="var(--gold)" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                    <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2" />
                  </svg>
                </div>
                <div style={{ textAlign: "center" }}>
                  <p style={{ fontSize: 13, fontWeight: 500, color: "var(--text)", letterSpacing: 0.5 }}>Multi-Award Winner</p>
                  <p style={{ fontSize: 11, color: "var(--gold)", letterSpacing: 1, textTransform: "uppercase", marginTop: 2 }}>Fine Art Photography</p>
                </div>
              </div>

              {/* Divider */}
              <div style={{ width: 1, height: 60, background: "var(--border)", flexShrink: 0 }} className="award-divider" />

              {/* 20+ Years */}
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 12 }}>
                <div style={{ width: 80, height: 80, borderRadius: "50%", border: "1px solid var(--gold)", display: "flex", alignItems: "center", justifyContent: "center", background: "rgba(201,169,110,0.08)" }}>
                  <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="var(--gold)" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                    <circle cx="12" cy="12" r="10" />
                    <path d="M12 6v6l4 2" />
                  </svg>
                </div>
                <div style={{ textAlign: "center" }}>
                  <p style={{ fontSize: 13, fontWeight: 500, color: "var(--text)", letterSpacing: 0.5 }}>20+ Years</p>
                  <p style={{ fontSize: 11, color: "var(--gold)", letterSpacing: 1, textTransform: "uppercase", marginTop: 2 }}>Professional Career</p>
                </div>
              </div>

              {/* Divider */}
              <div style={{ width: 1, height: 60, background: "var(--border)", flexShrink: 0 }} className="award-divider" />

              {/* International */}
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 12 }}>
                <div style={{ width: 80, height: 80, borderRadius: "50%", border: "1px solid var(--gold)", display: "flex", alignItems: "center", justifyContent: "center", background: "rgba(201,169,110,0.08)" }}>
                  <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="var(--gold)" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                    <circle cx="12" cy="12" r="10" />
                    <line x1="2" y1="12" x2="22" y2="12" />
                    <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z" />
                  </svg>
                </div>
                <div style={{ textAlign: "center" }}>
                  <p style={{ fontSize: 13, fontWeight: 500, color: "var(--text)", letterSpacing: 0.5 }}>3 Continents</p>
                  <p style={{ fontSize: 11, color: "var(--gold)", letterSpacing: 1, textTransform: "uppercase", marginTop: 2 }}>Africa · Europe · Americas</p>
                </div>
              </div>
            </div>
          </Reveal>
          <Reveal delay={0.3}>
            <p style={{ textAlign: "center", marginTop: 32, fontSize: 13, color: "var(--text-muted)", fontStyle: "italic", maxWidth: 600, margin: "32px auto 0" }}>
              &ldquo;Honoring The Most Extraordinary Photographers of Our Time&rdquo; — reFocus Awards
            </p>
          </Reveal>
        </div>
      </section>

      {/* ═══ ABOUT ═══ */}
      <section id="about" className="section-lg" style={{ padding: "140px 0" }}>
        <div className="container">
          <div className="about-grid" style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 80, alignItems: "center" }}>
            <Reveal>
              <div>
                <p style={{ fontSize: 12, letterSpacing: 4, textTransform: "uppercase", color: "var(--gold)", marginBottom: 24 }}>About Marie</p>
                <h2 style={{ fontSize: "clamp(1.8rem, 4vw, 3.5rem)", lineHeight: 1.2, marginBottom: 32, letterSpacing: -1 }}>
                  Two decades of<br /><em style={{ fontStyle: "italic", color: "var(--gold)" }}>seeing the world</em>
                </h2>
                <p style={{ fontSize: "clamp(14px, 2.5vw, 16px)", color: "var(--text-muted)", lineHeight: 1.9, marginBottom: 24 }}>
                  Marie Frankel is a multiple award-winning photographer based in Southern Africa. With a career spanning more than twenty years, her portfolio has been praised as captivating, expressive, and extraordinary.
                </p>
                <p style={{ fontSize: "clamp(14px, 2.5vw, 16px)", color: "var(--text-muted)", lineHeight: 1.9, marginBottom: 32 }}>
                  Her passion for photography focuses on the medium as visual art. Marie has travelled the world, documenting scenes across the African continent, Europe, and the Americas. Harmony with nature is a core theme that resonates across all of her work.
                </p>
                <p style={{ fontSize: "clamp(14px, 2.5vw, 16px)", color: "var(--text-muted)", lineHeight: 1.9, marginBottom: 32 }}>
                  When she is not travelling the globe, Marie shares her time between Johannesburg and the Greater Kruger Park in South Africa, where she conducts private photographic workshops, tours, and masterclasses.
                </p>
                <blockquote style={{ borderLeft: "2px solid var(--gold)", paddingLeft: 24, fontFamily: "'Playfair Display', serif", fontSize: "clamp(16px, 2.5vw, 18px)", fontStyle: "italic", color: "var(--text)", lineHeight: 1.7 }}>
                  &ldquo;The art of seeing is a remarkable sense that a lot of people take for granted, but as photographers, we find it so exciting sharing what we&apos;ve seen.&rdquo;
                </blockquote>
              </div>
            </Reveal>
            <Reveal delay={0.2}>
              <div style={{ position: "relative" }}>
                <img className="about-image" src={IMG.about} alt="Marie Frankel Photography" style={{ width: "100%", height: 600, objectFit: "cover" }} />
                <div className="about-image-border" style={{ position: "absolute", inset: 0, border: "1px solid var(--gold)", opacity: 0.3, margin: -16 }} />
              </div>
            </Reveal>
          </div>
        </div>
      </section>

      {/* ═══ GALLERY ═══ */}
      <section id="gallery" className="section-lg" style={{ padding: "100px 0 140px", borderTop: "1px solid var(--border)" }}>
        <div className="container">
          <Reveal>
            <div style={{ textAlign: "center", marginBottom: "clamp(40px, 8vw, 80px)" }}>
              <p style={{ fontSize: 12, letterSpacing: 4, textTransform: "uppercase", color: "var(--gold)", marginBottom: 16 }}>Portfolio</p>
              <h2 style={{ fontSize: "clamp(1.8rem, 4vw, 3.5rem)", letterSpacing: -1 }}>Selected Collections</h2>
            </div>
          </Reveal>

          <div className="gallery-grid" style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 24 }}>
            {COLLECTIONS.map((col, i) => (
              <Reveal key={i} delay={i * 0.1}>
                <a href={col.link} target="_blank" rel="noopener noreferrer" style={{ display: "block", position: "relative", overflow: "hidden", cursor: "pointer" }}>
                  <div style={{ position: "relative", overflow: "hidden" }}>
                    <img className="gallery-img" src={col.img} alt={col.title} style={{ width: "100%", height: 400, objectFit: "cover", transition: "transform 0.8s ease, filter 0.8s ease", filter: "brightness(0.7)" }} onMouseEnter={e => { (e.target as HTMLImageElement).style.transform = "scale(1.05)"; (e.target as HTMLImageElement).style.filter = "brightness(0.5)"; }} onMouseLeave={e => { (e.target as HTMLImageElement).style.transform = "scale(1)"; (e.target as HTMLImageElement).style.filter = "brightness(0.7)"; }} />
                    <div className="gallery-overlay" style={{ position: "absolute", bottom: 0, left: 0, right: 0, padding: "40px 32px", background: "linear-gradient(transparent, rgba(0,0,0,0.8))" }}>
                      <h3 style={{ fontSize: 22, marginBottom: 8, letterSpacing: 0.5 }}>{col.title}</h3>
                      <p style={{ fontSize: 14, color: "var(--text-muted)", lineHeight: 1.6 }}>{col.desc}</p>
                      <span style={{ display: "inline-block", marginTop: 12, fontSize: 11, letterSpacing: 3, textTransform: "uppercase", color: "var(--gold)" }}>View Collection →</span>
                    </div>
                  </div>
                </a>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      {/* ═══ QUOTE BREAK ═══ */}
      <section className="section-md" style={{ padding: "120px 0", position: "relative", overflow: "hidden" }}>
        <div className="parallax-bg" style={{ position: "absolute", inset: 0, backgroundImage: `url(${IMG.quoteBreak})`, backgroundSize: "cover", backgroundPosition: "center", backgroundAttachment: "fixed", filter: "brightness(0.2)" }} />
        <div className="container" style={{ position: "relative", textAlign: "center" }}>
          <Reveal>
            <blockquote style={{ fontFamily: "'Playfair Display', serif", fontSize: "clamp(1.3rem, 3vw, 2.5rem)", fontStyle: "italic", lineHeight: 1.6, maxWidth: 800, margin: "0 auto", color: "var(--text)" }}>
              &ldquo;Spending time in nature as a fine art photographer is a unique and fulfilling experience.&rdquo;
            </blockquote>
            <p style={{ marginTop: 24, fontSize: 12, letterSpacing: 3, textTransform: "uppercase", color: "var(--gold)" }}>— Marie Frankel</p>
          </Reveal>
        </div>
      </section>

      {/* ═══ MASTERCLASSES ═══ */}
      <section id="masterclasses" className="section-lg" style={{ padding: "140px 0", borderTop: "1px solid var(--border)" }}>
        <div className="container">
          <Reveal>
            <div style={{ textAlign: "center", marginBottom: "clamp(40px, 8vw, 80px)" }}>
              <p style={{ fontSize: 12, letterSpacing: 4, textTransform: "uppercase", color: "var(--gold)", marginBottom: 16 }}>Learn With Marie</p>
              <h2 style={{ fontSize: "clamp(1.8rem, 4vw, 3.5rem)", letterSpacing: -1, marginBottom: 20 }}>Photography Masterclasses</h2>
              <p style={{ fontSize: "clamp(14px, 2.5vw, 16px)", color: "var(--text-muted)", maxWidth: 650, margin: "0 auto", lineHeight: 1.8 }}>
                Personalised sessions for emerging and professional photographers. Discover your artistic voice, channel your unique vision, and develop your authentic personal style.
              </p>
            </div>
          </Reveal>

          <div className="mc-grid" style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 20, marginBottom: "clamp(40px, 8vw, 80px)" }}>
            {MASTERCLASSES.map((mc, i) => (
              <Reveal key={i} delay={i * 0.1}>
                <div className="mc-card" style={{ background: "var(--bg-card)", border: "1px solid var(--border)", padding: "40px 28px", textAlign: "center", transition: "border-color 0.3s", cursor: "pointer" }} onMouseEnter={e => (e.currentTarget.style.borderColor = "var(--gold)")} onMouseLeave={e => (e.currentTarget.style.borderColor = "var(--border)")}>
                  <span style={{ fontSize: 32, display: "block", marginBottom: 20 }}>{mc.icon}</span>
                  <p style={{ fontSize: 12, letterSpacing: 2, textTransform: "uppercase", color: "var(--gold)", marginBottom: 8 }}>{mc.duration}</p>
                  <h3 style={{ fontSize: "clamp(17px, 2.5vw, 20px)", marginBottom: 16, letterSpacing: 0.5 }}>{mc.title}</h3>
                  <p style={{ fontSize: 14, color: "var(--text-muted)", lineHeight: 1.7 }}>{mc.desc}</p>
                </div>
              </Reveal>
            ))}
          </div>

          <Reveal>
            <div className="skills-grid" style={{ background: "var(--bg-card)", border: "1px solid var(--border)", padding: "60px", display: "grid", gridTemplateColumns: "1fr 1fr", gap: 60 }}>
              <div>
                <h3 style={{ fontSize: "clamp(20px, 3vw, 24px)", marginBottom: 24, color: "var(--gold)" }}>What You&apos;ll Learn</h3>
                <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
                  {SKILLS.map((skill, i) => (
                    <div key={i} style={{ display: "flex", alignItems: "center", gap: 12 }}>
                      <span style={{ color: "var(--gold)", fontSize: 14, flexShrink: 0 }}>◆</span>
                      <span style={{ fontSize: 15, color: "var(--text-muted)" }}>{skill}</span>
                    </div>
                  ))}
                </div>
              </div>
              <div>
                <h3 style={{ fontSize: "clamp(20px, 3vw, 24px)", marginBottom: 24, color: "var(--gold)" }}>Who Should Sign Up?</h3>
                <p style={{ fontSize: 15, color: "var(--text-muted)", lineHeight: 1.8, marginBottom: 32 }}>
                  Whether you&apos;re an emerging photographer seeking your niche, or a professional looking to elevate your artistry and brand, Marie&apos;s personalised approach meets you exactly where you are.
                </p>
                <a href="#contact" style={{ display: "inline-block", padding: "14px 36px", background: "var(--gold)", color: "var(--bg)", fontSize: 12, letterSpacing: 3, textTransform: "uppercase", fontWeight: 500, transition: "opacity 0.3s" }}>
                  Book a Session
                </a>
              </div>
            </div>
          </Reveal>
        </div>
      </section>

      {/* ═══ PRESS / ACCLAIM ═══ */}
      <section className="section-md" style={{ padding: "80px 0", borderTop: "1px solid var(--border)", borderBottom: "1px solid var(--border)" }}>
        <div className="container">
          <Reveal>
            <div className="acclaim-row" style={{ display: "flex", justifyContent: "center", gap: 80, textAlign: "center", flexWrap: "wrap" }}>
              {["Captivating", "Evocative", "Remarkable", "Extraordinary"].map((word, i) => (
                <div key={i}>
                  <p style={{ fontFamily: "'Playfair Display', serif", fontSize: "clamp(1.3rem, 3vw, 2.5rem)", fontStyle: "italic", color: i % 2 === 0 ? "var(--gold)" : "var(--text)" }}>{word}</p>
                </div>
              ))}
            </div>
          </Reveal>
        </div>
      </section>

      {/* ═══ BLOG ═══ */}
      <section className="section-lg" style={{ padding: "120px 0" }}>
        <div className="container">
          <Reveal>
            <div style={{ marginBottom: "clamp(32px, 6vw, 60px)" }}>
              <p style={{ fontSize: 12, letterSpacing: 4, textTransform: "uppercase", color: "var(--gold)", marginBottom: 16 }}>From the Journal</p>
              <h2 style={{ fontSize: "clamp(1.8rem, 4vw, 3rem)", letterSpacing: -1 }}>Latest Insights</h2>
            </div>
          </Reveal>
          <div style={{ display: "flex", flexDirection: "column", gap: 0 }}>
            {BLOG_POSTS.map((post, i) => (
              <Reveal key={i} delay={i * 0.1}>
                <a href={post.link} target="_blank" rel="noopener noreferrer" className="blog-link" style={{ display: "flex", justifyContent: "space-between", alignItems: "center", padding: "32px 0", borderTop: "1px solid var(--border)", transition: "padding-left 0.3s" }} onMouseEnter={e => (e.currentTarget.style.paddingLeft = "16px")} onMouseLeave={e => (e.currentTarget.style.paddingLeft = "0")}>
                  <div>
                    <h3 style={{ fontSize: 20, marginBottom: 4 }}>{post.title}</h3>
                    <p style={{ fontSize: 13, color: "var(--text-muted)" }}>{post.date}</p>
                  </div>
                  <span style={{ fontSize: 12, letterSpacing: 2, textTransform: "uppercase", color: "var(--gold)", flexShrink: 0 }}>Read →</span>
                </a>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      {/* ═══ CONTACT ═══ */}
      <section id="contact" className="section-lg" style={{ padding: "120px 0", borderTop: "1px solid var(--border)", background: "var(--bg-card)" }}>
        <div className="container">
          <div className="contact-grid" style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 80 }}>
            <Reveal>
              <div>
                <p style={{ fontSize: 12, letterSpacing: 4, textTransform: "uppercase", color: "var(--gold)", marginBottom: 24 }}>Get in Touch</p>
                <h2 style={{ fontSize: "clamp(1.8rem, 4vw, 3rem)", letterSpacing: -1, marginBottom: 24 }}>Let&apos;s Create Together</h2>
                <p style={{ fontSize: "clamp(14px, 2.5vw, 16px)", color: "var(--text-muted)", lineHeight: 1.8, marginBottom: 40 }}>
                  Whether you&apos;re interested in a masterclass, a collaboration, or simply want to discuss the art of photography — Marie would love to hear from you.
                </p>
                <div className="social-links" style={{ display: "flex", gap: 20 }}>
                  {[
                    { name: "Instagram", url: "https://www.instagram.com/mariefrankel_fineart/" },
                    { name: "Facebook", url: "https://www.facebook.com/mfrankelphotography" },
                    { name: "Pinterest", url: "https://www.pinterest.dk/mariefrankelphotography/_created/" },
                    { name: "LinkedIn", url: "https://www.linkedin.com/in/mariefrankelphotography/" },
                  ].map((social, i) => (
                    <a key={i} href={social.url} target="_blank" rel="noopener noreferrer" style={{ padding: "10px 20px", border: "1px solid var(--border)", fontSize: 12, letterSpacing: 1, textTransform: "uppercase", color: "var(--text-muted)", transition: "all 0.3s" }} onMouseEnter={e => { e.currentTarget.style.borderColor = "var(--gold)"; e.currentTarget.style.color = "var(--gold)"; }} onMouseLeave={e => { e.currentTarget.style.borderColor = "var(--border)"; e.currentTarget.style.color = "var(--text-muted)"; }}>
                      {social.name}
                    </a>
                  ))}
                </div>
              </div>
            </Reveal>
            <Reveal delay={0.2}>
              <form style={{ display: "flex", flexDirection: "column", gap: 20 }} onSubmit={e => e.preventDefault()}>
                <input type="text" placeholder="Your Name" style={{ background: "transparent", border: "1px solid var(--border)", padding: "16px 20px", color: "var(--text)", fontSize: 14, fontFamily: "inherit", outline: "none", width: "100%" }} />
                <input type="email" placeholder="Your Email" style={{ background: "transparent", border: "1px solid var(--border)", padding: "16px 20px", color: "var(--text)", fontSize: 14, fontFamily: "inherit", outline: "none", width: "100%" }} />
                <input type="text" placeholder="Subject" style={{ background: "transparent", border: "1px solid var(--border)", padding: "16px 20px", color: "var(--text)", fontSize: 14, fontFamily: "inherit", outline: "none", width: "100%" }} />
                <textarea placeholder="Your Message" rows={5} style={{ background: "transparent", border: "1px solid var(--border)", padding: "16px 20px", color: "var(--text)", fontSize: 14, fontFamily: "inherit", outline: "none", resize: "vertical", width: "100%" }} />
                <button type="submit" style={{ padding: "16px 40px", background: "var(--gold)", color: "var(--bg)", border: "none", fontSize: 12, letterSpacing: 3, textTransform: "uppercase", fontWeight: 500, cursor: "pointer", fontFamily: "inherit", transition: "opacity 0.3s", width: "100%" }}>
                  Send Message
                </button>
              </form>
            </Reveal>
          </div>
        </div>
      </section>

      {/* ═══ FOOTER ═══ */}
      <footer style={{ padding: "40px 0", borderTop: "1px solid var(--border)" }}>
        <div className="container footer-inner" style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <p style={{ fontSize: 12, color: "var(--text-muted)" }}>© {new Date().getFullYear()} Marie Frankel. All Rights Reserved.</p>
          <div className="footer-links" style={{ display: "flex", gap: 24 }}>
            <a href="https://mariefrankel.com" target="_blank" rel="noopener noreferrer" style={{ fontSize: 12, color: "var(--text-muted)", letterSpacing: 1 }}>mariefrankel.com</a>
            <a href="https://www.instagram.com/mariefrankel_fineart/" target="_blank" rel="noopener noreferrer" style={{ fontSize: 12, color: "var(--text-muted)", letterSpacing: 1 }}>Instagram</a>
          </div>
        </div>
      </footer>

    </div>
  );
}
