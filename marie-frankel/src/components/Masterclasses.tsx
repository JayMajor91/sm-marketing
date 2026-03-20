"use client";

import { motion } from "framer-motion";
import AnimatedSection from "./AnimatedSection";

const masterclasses = [
  {
    title: "Consultation",
    duration: "1 Hour",
    description:
      "A focused session to discuss your photographic vision, assess your current portfolio, and map out your artistic direction.",
    features: ["Portfolio review", "Goal setting", "Personalised feedback"],
  },
  {
    title: "Online Tutorial",
    duration: "2 Hours",
    description:
      "Dive deeper into fine art photography techniques with hands-on guidance tailored to your specific interests and skill level.",
    features: [
      "Fine art techniques",
      "Editing walkthrough",
      "Creative direction",
    ],
    featured: true,
  },
  {
    title: "Mentoring",
    duration: "5 Hours",
    description:
      "An immersive mentoring experience covering everything from finding your niche to building your artistic brand and portfolio.",
    features: [
      "Niche development",
      "Brand building",
      "Portfolio development",
    ],
  },
  {
    title: "Full Masterclass",
    duration: "10 Hours",
    description:
      "The complete transformation — a personalised one-on-one masterclass covering every aspect of becoming a successful fine art photographer.",
    features: [
      "Complete programme",
      "Marketing strategy",
      "Website & portfolio",
    ],
    featured: true,
  },
];

const learningPoints = [
  "Defining your photographic goals & artistic vision",
  "Fine art photography techniques & post-processing",
  "Portfolio development & curation",
  "Artistic brand development",
  "Marketing & social media strategy",
  "Website and portfolio editing",
];

export default function Masterclasses() {
  return (
    <section id="masterclasses" className="py-28 md:py-36 px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        <AnimatedSection className="text-center mb-20">
          <p className="text-[#c9a96e] text-sm tracking-[0.3em] uppercase mb-4">
            Learn & Grow
          </p>
          <h2 className="font-[family-name:var(--font-playfair)] text-3xl md:text-4xl lg:text-5xl font-light mb-6">
            Masterclasses & Mentoring
          </h2>
          <p className="text-gray-500 max-w-2xl mx-auto text-[15px] leading-relaxed">
            Personalised online sessions via Zoom, designed for emerging and
            professional photographers seeking to elevate their craft and build a
            sustainable artistic practice.
          </p>
          <div className="w-16 h-px bg-[#c9a96e] mx-auto mt-8" />
        </AnimatedSection>

        {/* Cards */}
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-24">
          {masterclasses.map((item, index) => (
            <AnimatedSection key={item.title} delay={index * 0.1}>
              <motion.div
                whileHover={{ y: -8 }}
                transition={{ duration: 0.3 }}
                className={`relative p-8 border transition-colors duration-500 h-full flex flex-col ${
                  item.featured
                    ? "border-[#c9a96e]/30 bg-[#0d0d0d]"
                    : "border-white/5 bg-[#0d0d0d] hover:border-[#c9a96e]/20"
                }`}
              >
                {item.featured && (
                  <div className="absolute top-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-[#c9a96e] to-transparent" />
                )}

                <p className="text-[#c9a96e] text-xs tracking-[0.3em] uppercase mb-2">
                  {item.duration}
                </p>
                <h3 className="font-[family-name:var(--font-playfair)] text-xl mb-4">
                  {item.title}
                </h3>
                <p className="text-gray-500 text-sm leading-relaxed mb-6 flex-grow">
                  {item.description}
                </p>

                <ul className="space-y-2 mb-8">
                  {item.features.map((feature) => (
                    <li
                      key={feature}
                      className="flex items-center gap-2 text-sm text-gray-400"
                    >
                      <span className="w-1 h-1 bg-[#c9a96e] rounded-full" />
                      {feature}
                    </li>
                  ))}
                </ul>

                <a
                  href="#contact"
                  className="text-sm tracking-widest uppercase text-[#c9a96e] hover:text-[#d4ba85] transition-colors mt-auto"
                >
                  Enquire →
                </a>
              </motion.div>
            </AnimatedSection>
          ))}
        </div>

        {/* What you'll learn */}
        <AnimatedSection>
          <div className="max-w-4xl mx-auto">
            <div className="grid md:grid-cols-2 gap-12 items-center">
              <div>
                <h3 className="font-[family-name:var(--font-playfair)] text-2xl md:text-3xl font-light mb-8">
                  What You&apos;ll Learn
                </h3>
                <ul className="space-y-4">
                  {learningPoints.map((point, i) => (
                    <AnimatedSection key={i} delay={i * 0.1}>
                      <li className="flex items-start gap-4 text-gray-400 text-[15px]">
                        <span className="w-6 h-px bg-[#c9a96e] mt-3 shrink-0" />
                        {point}
                      </li>
                    </AnimatedSection>
                  ))}
                </ul>
              </div>
              <div className="text-center md:text-left">
                <blockquote className="border-l-2 border-[#c9a96e] pl-6">
                  <p className="font-[family-name:var(--font-playfair)] text-lg text-gray-300 italic leading-relaxed">
                    &ldquo;Spending time in nature as a fine art photographer is
                    a unique and fulfilling experience.&rdquo;
                  </p>
                  <footer className="mt-4 text-[#c9a96e] text-sm tracking-widest">
                    — Marie Frankel
                  </footer>
                </blockquote>
              </div>
            </div>
          </div>
        </AnimatedSection>
      </div>
    </section>
  );
}
