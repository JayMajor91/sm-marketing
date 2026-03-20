"use client";

import { motion } from "framer-motion";
import AnimatedSection from "./AnimatedSection";
import Image from "next/image";

const collections = [
  {
    title: "Horses of The Sea",
    subtitle: "Colour & Monochrome Collection",
    description:
      "A breathtaking series capturing the raw power and grace of horses as they dance with the ocean — wild, free, and untamed.",
    image:
      "https://images.unsplash.com/photo-1553284965-83fd3e82fa5a?w=1200&q=80",
    alt: "Horse running near the ocean",
  },
  {
    title: "The Herd",
    subtitle: "Colour & Monochrome Collection",
    description:
      "An intimate portrait of Africa's gentle giants, moving through the savanna with ancient wisdom and quiet majesty.",
    image:
      "https://images.unsplash.com/photo-1549366021-9f761d450615?w=1200&q=80",
    alt: "Elephants walking in African savanna",
  },
];

export default function Gallery() {
  return (
    <section id="gallery" className="py-28 md:py-36 bg-[#080808]">
      <div className="max-w-7xl mx-auto px-6 lg:px-8">
        <AnimatedSection className="text-center mb-20">
          <p className="text-[#c9a96e] text-sm tracking-[0.3em] uppercase mb-4">
            Collections
          </p>
          <h2 className="font-[family-name:var(--font-playfair)] text-3xl md:text-4xl lg:text-5xl font-light">
            Featured Gallery
          </h2>
          <div className="w-16 h-px bg-[#c9a96e] mx-auto mt-8" />
        </AnimatedSection>

        <div className="space-y-24">
          {collections.map((collection, index) => (
            <AnimatedSection key={collection.title} delay={index * 0.2}>
              <motion.div
                whileHover={{ scale: 1.01 }}
                transition={{ duration: 0.5 }}
                className="group relative grid md:grid-cols-2 gap-0 overflow-hidden bg-[#0d0d0d] border border-white/5"
              >
                {/* Image */}
                <div
                  className={`relative aspect-[4/3] md:aspect-auto overflow-hidden ${
                    index % 2 === 1 ? "md:order-2" : ""
                  }`}
                >
                  <Image
                    src={collection.image}
                    alt={collection.alt}
                    fill
                    className="object-cover transition-transform duration-700 group-hover:scale-105"
                    sizes="(max-width: 768px) 100vw, 50vw"
                  />
                  <div className="absolute inset-0 bg-black/10 group-hover:bg-black/0 transition-colors duration-500" />
                </div>

                {/* Text */}
                <div className="flex flex-col justify-center p-10 md:p-16">
                  <p className="text-[#c9a96e] text-xs tracking-[0.3em] uppercase mb-3">
                    {collection.subtitle}
                  </p>
                  <h3 className="font-[family-name:var(--font-playfair)] text-2xl md:text-3xl lg:text-4xl font-light mb-6">
                    {collection.title}
                  </h3>
                  <p className="text-gray-500 leading-relaxed mb-8 text-[15px]">
                    {collection.description}
                  </p>
                  <div>
                    <a
                      href="#"
                      className="inline-flex items-center gap-3 text-sm tracking-widest uppercase text-[#c9a96e] hover:text-[#d4ba85] transition-colors group/link"
                    >
                      View Full Collection
                      <span className="inline-block w-8 h-px bg-[#c9a96e] group-hover/link:w-12 transition-all duration-300" />
                    </a>
                  </div>
                </div>
              </motion.div>
            </AnimatedSection>
          ))}
        </div>

        {/* Additional gallery grid */}
        <AnimatedSection delay={0.3} className="mt-24">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            {[
              "https://images.unsplash.com/photo-1547471080-7cc2caa01a7e?w=600&q=80",
              "https://images.unsplash.com/photo-1535941339077-2dd1c7963098?w=600&q=80",
              "https://images.unsplash.com/photo-1504700610630-ac6aeaee56b3?w=600&q=80",
              "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=600&q=80",
            ].map((src, i) => (
              <motion.div
                key={i}
                whileHover={{ scale: 1.03 }}
                className="relative aspect-square overflow-hidden cursor-pointer"
              >
                <Image
                  src={src}
                  alt={`Gallery image ${i + 1}`}
                  fill
                  className="object-cover transition-all duration-500 hover:brightness-110"
                  sizes="(max-width: 768px) 50vw, 25vw"
                />
                <div className="absolute inset-0 bg-black/20 hover:bg-black/0 transition-colors duration-500" />
              </motion.div>
            ))}
          </div>
        </AnimatedSection>
      </div>
    </section>
  );
}
