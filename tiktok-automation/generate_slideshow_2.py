#!/usr/bin/env python3
"""
Generate Illustrated Slideshow #2: "Stop posting content nobody sees"
Uses the same engine from generate_illustrated_batch.py
"""

import sys
sys.path.insert(0, '.')

from generate_illustrated_batch import generate_slideshow

SLIDESHOW_2 = {
    "id": "stop_posting_nobody_sees",
    "title": "Stop posting content nobody sees",
    "slides": [
        {
            "headline": "Stop posting content\nnobody sees",
            "subtitle": "Here's what actually works in 2026",
            "emotion": "a frustrated annoyed expression, arms crossed",
            "scene": "The robot is standing in a vast empty desert, shouting into a megaphone. Tumbleweeds roll by. A huge billboard behind shows social media posts with ZERO likes and ZERO comments. Dust and wind effects. Lonely desolate feeling. A wilted plant nearby."
        },
        {
            "headline": "1 — Hook in the first line",
            "subtitle": "You have 0.5 seconds to stop the scroll",
            "emotion": "an intense laser-focused expression, pointing directly at the viewer",
            "scene": "The robot is holding a giant golden fishing hook that is catching floating eyeball icons (representing attention). A huge stopwatch shows 0.5 seconds. Phone screens float around showing social feeds being scrolled rapidly. Dynamic action scene with speed lines."
        },
        {
            "headline": "2 — Teach one thing clearly",
            "subtitle": "Confused people don't follow or buy",
            "emotion": "a wise professor expression, wearing tiny round glasses over the screen face",
            "scene": "The robot is standing at a classroom chalkboard. On the board is ONE simple diagram (a circle with an arrow — very clean). Students (small human silhouettes) sit in desks with lightbulbs appearing above their heads. Clean organized classroom with books and an apple on desk."
        },
        {
            "headline": "3 — Use pattern interrupts",
            "subtitle": "Break expectations to keep attention",
            "emotion": "a mischievous surprised expression with wide eyes",
            "scene": "The robot is popping out of a jack-in-the-box contraption, surprising a crowd of small human figures who jump back with exclamation marks above their heads. Confetti and stars exploding outward. A phone screen nearby shows a thumb stopping mid-scroll. Carnival/circus atmosphere."
        },
        {
            "headline": "4 — Post when they're online",
            "subtitle": "Timing beats talent every time",
            "emotion": "a smart calculating expression, tapping chin thoughtfully",
            "scene": "The robot is standing next to a giant clock face with golden hands. Around the clock, certain hours glow green (peak times) while others are dim red. A calendar on the wall has gold stars on specific days. Small charts show engagement spikes at certain hours. Observatory/time-keeper room setting."
        },
        {
            "headline": "5 — AI does the heavy lifting",
            "subtitle": "Generate, schedule, optimize on autopilot",
            "emotion": "a relaxed cool expression, leaning back casually with sunglasses on the cap",
            "scene": "The robot is lounging in a beach chair on a tropical beach, sipping from a coconut drink with a tiny umbrella. Behind it, a wall of robot arms and conveyor belts automatically create and sort social media post cards. Palm trees, ocean waves, sunset sky. Automation happening in background while robot relaxes."
        },
        {
            "headline": "Want the full system?",
            "subtitle": "AI Enabled Marketer — Link in bio 👆",
            "emotion": "a welcoming excited expression, both arms open wide inviting the viewer",
            "scene": "The robot stands on a stage under a spotlight, arms open wide. A glowing path leads from the viewer toward the robot. On either side of the path, before-and-after screens show: left side has sad zero-engagement posts, right side has posts with thousands of hearts and comments. Confetti rains down. Warm golden stage lighting."
        }
    ]
}

if __name__ == "__main__":
    print("=" * 60)
    print("🎨 GENERATING SLIDESHOW #2: Stop posting content nobody sees")
    print("=" * 60)
    
    result = generate_slideshow(SLIDESHOW_2)
    
    print("\n" + "=" * 60)
    print("🏁 GENERATION COMPLETE")
    print(f"📂 Output: {result}")
    print(f"💰 Estimated cost: ${len(SLIDESHOW_2['slides']) * 0.08:.2f}")
    print("=" * 60)
