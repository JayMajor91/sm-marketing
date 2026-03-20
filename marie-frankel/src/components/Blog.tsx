"use client";

import { motion } from "framer-motion";
import AnimatedSection from "./AnimatedSection";
import Image from "next/image";

const posts = [
  {
    title: "Tips for Improving Your Wildlife Photography",
    date: "November 2023",
    excerpt:
      "Discover essential techniques to capture stunning wildlife images, from understanding animal behaviour to mastering light in the African bush.",
    image:
      "https://images.unsplash.com/photo-1564760055775-d63b17a55c44?w=800&q=80",
    alt: "Wildlife photography",
  },
  {
    title: "Wildlife Photography Tips for Absolute Beginners",
    date: "February 2023",
    excerpt:
      "Starting your wildlife photography journey? Here are the fundamentals every beginner needs to know before heading into the field.",
    image:
      "https://images.unsplash.com/photo-1516426122078-c23e76319801?w=800&q=80",
    alt: "Beginner wildlife photography",
  },
  {
    title: "The 5 Best Places to Photograph Wildlife in South Africa",
    date: "February 2023",
    excerpt:
      "From the iconic Kruger National Park to hidden gems along the coast, explore South Africa's premier wildlife photography destinations.",
    image:
      "https://images.unsplash.com/photo-1523805009345-7448845a9e53?w=800&q=80",
    alt: "South African landscape",
  },
];

export default function Blog() {
  return (
    <section id="blog" className="py-28 md:py-36 px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        <AnimatedSection className="text-center mb-20">
          <p className="text-[#c9a96e] text-sm tracking-[0.3em] uppercase mb-4">
            From the Field
          </p>
          <h2 className="font-[family-name:var(--font-playfair)] text-3xl md:text-4xl lg:text-5xl font-light">
            Journal
          </h2>
          <div className="w-16 h-px bg-[#c9a96e] mx-auto mt-8" />
        </AnimatedSection>

        <div className="grid md:grid-cols-3 gap-8">
          {posts.map((post, index) => (
            <AnimatedSection key={index} delay={index * 0.15}>
              <motion.article
                whileHover={{ y: -6 }}
                transition={{ duration: 0.3 }}
                className="group cursor-pointer"
              >
                {/* Image */}
                <div className="relative aspect-[4/3] overflow-hidden mb-6">
                  <Image
                    src={post.image}
                    alt={post.alt}
                    fill
                    className="object-cover transition-transform duration-700 group-hover:scale-105"
                    sizes="(max-width: 768px) 100vw, 33vw"
                  />
                  <div className="absolute inset-0 bg-black/10 group-hover:bg-black/0 transition-colors duration-500" />
                </div>

                {/* Text */}
                <p className="text-[#c9a96e] text-xs tracking-[0.2em] uppercase mb-3">
                  {post.date}
                </p>
                <h3 className="font-[family-name:var(--font-playfair)] text-lg md:text-xl mb-3 group-hover:text-[#c9a96e] transition-colors duration-300">
                  {post.title}
                </h3>
                <p className="text-gray-500 text-sm leading-relaxed mb-4">
                  {post.excerpt}
                </p>
                <span className="inline-flex items-center gap-2 text-xs tracking-widest uppercase text-gray-600 group-hover:text-[#c9a96e] transition-colors">
                  Read more
                  <span className="w-4 h-px bg-current group-hover:w-8 transition-all duration-300" />
                </span>
              </motion.article>
            </AnimatedSection>
          ))}
        </div>
      </div>
    </section>
  );
}
