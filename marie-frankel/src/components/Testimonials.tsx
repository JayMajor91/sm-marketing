"use client";

import AnimatedSection from "./AnimatedSection";

const testimonials = [
  {
    quote:
      "Marie's work is nothing short of captivating. Each photograph draws you into a world where nature speaks its own language.",
    author: "Art Collector, Johannesburg",
  },
  {
    quote:
      "Evocative and deeply moving — her fine art photography transcends the medium and becomes something truly extraordinary.",
    author: "Gallery Curator",
  },
  {
    quote:
      "Remarkable artistry. Marie has an unparalleled ability to capture the soul of the wild in every frame she creates.",
    author: "Photography Magazine",
  },
];

export default function Testimonials() {
  return (
    <section className="py-28 md:py-36 bg-[#080808] relative overflow-hidden">
      {/* Subtle background pattern */}
      <div className="absolute inset-0 opacity-5">
        <div
          className="absolute inset-0"
          style={{
            backgroundImage:
              "radial-gradient(circle at 25% 50%, #c9a96e 1px, transparent 1px)",
            backgroundSize: "60px 60px",
          }}
        />
      </div>

      <div className="max-w-6xl mx-auto px-6 lg:px-8 relative z-10">
        <AnimatedSection className="text-center mb-20">
          <p className="text-[#c9a96e] text-sm tracking-[0.3em] uppercase mb-4">
            Praise
          </p>
          <h2 className="font-[family-name:var(--font-playfair)] text-3xl md:text-4xl lg:text-5xl font-light">
            Words of Acclaim
          </h2>
          <div className="w-16 h-px bg-[#c9a96e] mx-auto mt-8" />
        </AnimatedSection>

        <div className="grid md:grid-cols-3 gap-12">
          {testimonials.map((item, index) => (
            <AnimatedSection key={index} delay={index * 0.15}>
              <div className="text-center">
                {/* Decorative quote mark */}
                <span className="font-[family-name:var(--font-playfair)] text-6xl text-[#c9a96e]/20 leading-none block mb-4">
                  &ldquo;
                </span>
                <p className="text-gray-400 leading-relaxed text-[15px] mb-8 italic">
                  {item.quote}
                </p>
                <div className="w-8 h-px bg-[#c9a96e] mx-auto mb-4" />
                <p className="text-xs tracking-[0.2em] uppercase text-gray-600">
                  {item.author}
                </p>
              </div>
            </AnimatedSection>
          ))}
        </div>
      </div>
    </section>
  );
}
