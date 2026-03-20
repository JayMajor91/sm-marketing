"use client";

import AnimatedSection from "./AnimatedSection";

const socialLinks = [
  {
    name: "Instagram",
    handle: "@mariefrankel_fineart",
    url: "https://instagram.com/mariefrankel_fineart",
    icon: (
      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
        <path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.052.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98C8.333 23.986 8.741 24 12 24c3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z" />
      </svg>
    ),
  },
  {
    name: "Facebook",
    handle: "mfrankelphotography",
    url: "https://facebook.com/mfrankelphotography",
    icon: (
      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
        <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z" />
      </svg>
    ),
  },
  {
    name: "Pinterest",
    handle: "mariefrankelphotography",
    url: "https://pinterest.com/mariefrankelphotography",
    icon: (
      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
        <path d="M12.017 0C5.396 0 .029 5.367.029 11.987c0 5.079 3.158 9.417 7.618 11.162-.105-.949-.199-2.403.041-3.439.219-.937 1.406-5.957 1.406-5.957s-.359-.72-.359-1.781c0-1.668.967-2.914 2.171-2.914 1.023 0 1.518.769 1.518 1.69 0 1.029-.655 2.568-.994 3.995-.283 1.194.599 2.169 1.777 2.169 2.133 0 3.772-2.249 3.772-5.495 0-2.873-2.064-4.882-5.012-4.882-3.414 0-5.418 2.561-5.418 5.207 0 1.031.397 2.138.893 2.738a.36.36 0 01.083.345l-.333 1.36c-.053.22-.174.267-.402.161-1.499-.698-2.436-2.889-2.436-4.649 0-3.785 2.75-7.262 7.929-7.262 4.163 0 7.398 2.967 7.398 6.931 0 4.136-2.607 7.464-6.227 7.464-1.216 0-2.359-.631-2.75-1.378l-.748 2.853c-.271 1.043-1.002 2.35-1.492 3.146C9.57 23.812 10.763 24 12.017 24c6.624 0 11.99-5.367 11.99-11.988C24.007 5.367 18.641 0 12.017 0z" />
      </svg>
    ),
  },
  {
    name: "LinkedIn",
    handle: "mariefrankelphotography",
    url: "https://linkedin.com/in/mariefrankelphotography",
    icon: (
      <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
        <path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z" />
      </svg>
    ),
  },
];

export default function Contact() {
  return (
    <section id="contact" className="py-28 md:py-36 bg-[#080808]">
      <div className="max-w-5xl mx-auto px-6 lg:px-8">
        <AnimatedSection className="text-center mb-20">
          <p className="text-[#c9a96e] text-sm tracking-[0.3em] uppercase mb-4">
            Get in Touch
          </p>
          <h2 className="font-[family-name:var(--font-playfair)] text-3xl md:text-4xl lg:text-5xl font-light mb-6">
            Let&apos;s Connect
          </h2>
          <p className="text-gray-500 max-w-xl mx-auto text-[15px]">
            Interested in acquiring a fine art print, booking a masterclass, or
            collaborating? I&apos;d love to hear from you.
          </p>
          <div className="w-16 h-px bg-[#c9a96e] mx-auto mt-8" />
        </AnimatedSection>

        <div className="grid md:grid-cols-2 gap-16">
          {/* Contact form */}
          <AnimatedSection direction="left">
            <form className="space-y-6" onSubmit={(e) => e.preventDefault()}>
              <div>
                <label
                  htmlFor="name"
                  className="block text-xs tracking-[0.2em] uppercase text-gray-500 mb-2"
                >
                  Name
                </label>
                <input
                  id="name"
                  type="text"
                  className="w-full bg-transparent border-b border-white/10 py-3 text-sm text-white placeholder-gray-700 focus:border-[#c9a96e] focus:outline-none transition-colors"
                  placeholder="Your name"
                />
              </div>
              <div>
                <label
                  htmlFor="email"
                  className="block text-xs tracking-[0.2em] uppercase text-gray-500 mb-2"
                >
                  Email
                </label>
                <input
                  id="email"
                  type="email"
                  className="w-full bg-transparent border-b border-white/10 py-3 text-sm text-white placeholder-gray-700 focus:border-[#c9a96e] focus:outline-none transition-colors"
                  placeholder="your@email.com"
                />
              </div>
              <div>
                <label
                  htmlFor="subject"
                  className="block text-xs tracking-[0.2em] uppercase text-gray-500 mb-2"
                >
                  Subject
                </label>
                <select
                  id="subject"
                  className="w-full bg-transparent border-b border-white/10 py-3 text-sm text-gray-400 focus:border-[#c9a96e] focus:outline-none transition-colors appearance-none"
                >
                  <option value="" className="bg-[#0a0a0a]">
                    Select a subject
                  </option>
                  <option value="prints" className="bg-[#0a0a0a]">
                    Fine Art Prints
                  </option>
                  <option value="masterclass" className="bg-[#0a0a0a]">
                    Masterclass Enquiry
                  </option>
                  <option value="collaboration" className="bg-[#0a0a0a]">
                    Collaboration
                  </option>
                  <option value="other" className="bg-[#0a0a0a]">
                    Other
                  </option>
                </select>
              </div>
              <div>
                <label
                  htmlFor="message"
                  className="block text-xs tracking-[0.2em] uppercase text-gray-500 mb-2"
                >
                  Message
                </label>
                <textarea
                  id="message"
                  rows={4}
                  className="w-full bg-transparent border-b border-white/10 py-3 text-sm text-white placeholder-gray-700 focus:border-[#c9a96e] focus:outline-none transition-colors resize-none"
                  placeholder="Tell me about your enquiry..."
                />
              </div>
              <button
                type="submit"
                className="mt-4 px-8 py-3 border border-[#c9a96e] text-[#c9a96e] text-sm tracking-[0.2em] uppercase hover:bg-[#c9a96e] hover:text-[#0a0a0a] transition-all duration-500"
              >
                Send Message
              </button>
            </form>
          </AnimatedSection>

          {/* Social & info */}
          <AnimatedSection direction="right">
            <div className="space-y-10">
              <div>
                <h3 className="font-[family-name:var(--font-playfair)] text-xl mb-6">
                  Follow the Journey
                </h3>
                <div className="space-y-4">
                  {socialLinks.map((social) => (
                    <a
                      key={social.name}
                      href={social.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="flex items-center gap-4 text-gray-500 hover:text-[#c9a96e] transition-colors group"
                    >
                      <span className="text-gray-600 group-hover:text-[#c9a96e] transition-colors">
                        {social.icon}
                      </span>
                      <div>
                        <p className="text-sm text-gray-300 group-hover:text-[#c9a96e] transition-colors">
                          {social.name}
                        </p>
                        <p className="text-xs text-gray-600">
                          {social.handle}
                        </p>
                      </div>
                    </a>
                  ))}
                </div>
              </div>

              <div className="border-t border-white/5 pt-10">
                <h3 className="font-[family-name:var(--font-playfair)] text-xl mb-4">
                  Based In
                </h3>
                <p className="text-gray-500 text-sm leading-relaxed">
                  Johannesburg &amp; Greater Kruger Park
                  <br />
                  South Africa
                </p>
                <p className="text-gray-600 text-sm mt-4">
                  Working across Africa, Europe &amp; the Americas
                </p>
              </div>

              <div className="border-t border-white/5 pt-10">
                <h3 className="font-[family-name:var(--font-playfair)] text-xl mb-4">
                  Masterclass Sessions
                </h3>
                <p className="text-gray-500 text-sm leading-relaxed">
                  All sessions conducted via Zoom
                  <br />
                  Personalised to your individual goals
                </p>
              </div>
            </div>
          </AnimatedSection>
        </div>
      </div>
    </section>
  );
}
