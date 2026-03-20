"use client";

import AnimatedSection from "./AnimatedSection";
import Image from "next/image";

export default function About() {
  return (
    <section id="about" className="py-28 md:py-36 px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        <div className="grid md:grid-cols-2 gap-16 lg:gap-24 items-center">
          {/* Image side */}
          <AnimatedSection direction="left" delay={0.2}>
            <div className="relative aspect-[3/4] overflow-hidden">
              <Image
                src="https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800&q=80"
                alt="Southern African landscape"
                fill
                className="object-cover"
                sizes="(max-width: 768px) 100vw, 50vw"
              />
              {/* Gold border accent */}
              <div className="absolute inset-0 border border-[#c9a96e]/20" />
              <div className="absolute -bottom-3 -right-3 w-full h-full border border-[#c9a96e]/10 -z-10" />
            </div>
          </AnimatedSection>

          {/* Text side */}
          <div>
            <AnimatedSection>
              <p className="text-[#c9a96e] text-sm tracking-[0.3em] uppercase mb-4">
                About the Artist
              </p>
              <h2 className="font-[family-name:var(--font-playfair)] text-3xl md:text-4xl lg:text-5xl font-light mb-8 leading-tight">
                A Lifetime Devoted
                <br />
                <span className="italic">to Visual Art</span>
              </h2>
            </AnimatedSection>

            <AnimatedSection delay={0.2}>
              <p className="text-gray-400 leading-relaxed mb-6 text-[15px]">
                With over 20 years of experience, Marie Frankel has established
                herself as one of Southern Africa&apos;s most distinguished fine art
                photographers. Based between Johannesburg and the Greater Kruger
                Park, her lens has captured the untamed beauty of landscapes and
                wildlife across Africa, Europe, and the Americas.
              </p>
            </AnimatedSection>

            <AnimatedSection delay={0.3}>
              <p className="text-gray-400 leading-relaxed mb-10 text-[15px]">
                Her work embodies a deep harmony with nature — each image is not
                merely a photograph, but a piece of visual art that invites the
                viewer into a moment of stillness and wonder. Her collections
                have been praised as captivating, evocative, and remarkable.
              </p>
            </AnimatedSection>

            <AnimatedSection delay={0.4}>
              <blockquote className="border-l-2 border-[#c9a96e] pl-6 py-2">
                <p className="font-[family-name:var(--font-playfair)] text-lg md:text-xl text-gray-300 italic leading-relaxed">
                  &ldquo;The art of seeing is a remarkable sense that a lot of
                  people take for granted, but as photographers, we find it so
                  exciting sharing what we&apos;ve seen.&rdquo;
                </p>
                <footer className="mt-4 text-[#c9a96e] text-sm tracking-widest">
                  — Marie Frankel
                </footer>
              </blockquote>
            </AnimatedSection>
          </div>
        </div>
      </div>
    </section>
  );
}
