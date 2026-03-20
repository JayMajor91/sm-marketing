# Vals.ai Head of Content — Take-Home Assignment

## Part 1: Writing Sample & Portfolio
1. Share one previously published or written piece (ideally tech-related)
   - Include: purpose, target audience, context about the work
2. Portfolio link (personal site, Notion, Google Drive, etc.)
   - Also share relevant social media (LinkedIn, X) or campaign examples

## Part 2: Communications Exercise
- Access: bench-fe-git-oa-w2r-coder-vals-ai.vercel.app/benchmarks/medcode (password: ElectricSheep)
- Create: 1 LinkedIn post + 1 X post/thread
- LinkedIn audience: enterprise buyers
- X audience: AI researchers at foundation model labs + broader tech enthusiasts
- Tone: Vals AI — precise, informed, accessible
- Reference: linkedin.com/company/vals-ai/ and x.com/valsai
- Can include text, images, or short video reference points

## Part 3: Video Script
- Short script for video released 1-2 weeks after MedCode benchmark launch
- Target: punchy, 1 minute or less
- Clearly identify target audience
- Main deliverable: script/narration
- Optional: describe format/visuals

### Reference Video 1: "The Grading Gap: Where AI Falls Short in Education"
Script:
- AI helps students cheat on homework… But fails at grading it. Why?
- [show animated visual: homework → LM → correct; correct homework → LM → confused]
- Education is one of the most common applications of AI today.
- But right now, it's mostly used by students as a shortcut — cheating instead of learning.
- Meanwhile, teachers often spend up to half of their time grading — time that could be spent working with students directly.
- So if AI can do the homework, shouldn't it also be able to grade it?
- But that's the paradox: solving ≠ grading.
- To measure this, Vals built SAGE (Student Assessment with Generative Evaluation Benchmark).
- [show words on screen → transition to acronym "SAGE"]
- Testing how well AI can grade like a teacher: interpreting messy handwriting, recognizing partial credit, understanding common student errors.
- And the results were alarming.
- The same models students use to cheat on homework barely scored 50% when asked to *grade* those same assignments.
- That gap makes the opportunity crystal clear.
- If AI can close it, education gains a tool that supports learning instead of undermining it.
- Vals reveals where models fall short today, and points the way forward.

### Reference Video 2: "Vibe Code Bench" (Rayan walking + talking)
Script:
- *Walking into frame.* Stop vibe checking your vibe code.
- *Center frame: Rayan.* Today we're launching Vibe Code Bench, our new benchmark for end-to-end AI code generation.
- I'm Rayan from Vals AI, where we measure models' ability to perform real work.
- In Vibe Code Bench, we tested models' ability to go from zero to one. Each got the same specs and a dev environment: terminal access, database, browser, and up to 5 hours to deploy a web app.
- *Turn to camera 2* Spoiler alert, most of the models failed completely.
- *Turn back to camera 1* They suffered from installation errors, ignoring instructions, or giving up early.
- A couple did better, consistently submitting functional apps. A cursory check might've passed them.
- Buuut on closer inspection — vibes are only skin deep — models only implemented superficial features like login screens, while missing core functionality.
- While most benchmarks measure how AI assists engineers, we're measuring the end game: full autonomous development.
- This is the highest impact skill because it means anyone — regardless of technical background — can build software.
- That's the frontier. The gap from AI assistant to autonomous full stack developer is closing by the day, and there hasn't been a vibe check for that.
- If you want to know which model will get there first, check out Vibe Code Bench.

## Bonus: Market Research Prompt
In 1-2 short paragraphs, summarize:
- What types of content are successful in this space
- How Vals AI is currently positioned in the AI ecosystem
- One opportunity for improving/expanding communications strategy (media, community, content formats, narrative themes)
- Not required but helps show strategic thinking. Shorthand OK, be honest.

---

## MedCode Benchmark Data (from research)

### What It Is
- Evaluates AI's ability to assign ICD-10-CM diagnosis codes
- Uses real de-identified patient records
- Partners: Harvard Medical School + Protege
- Dataset: 2,755 primary/secondary diagnosis codes

### Key Results (from preview — corrected data)
- **#1 Gemini 3 Flash (12/25):** 55.92% — $0.5/$3, 44s latency
- **#2 GPT 5.1:** 52.73% — $1.25/$10, 55s latency
- **#3 Gemini 3 Pro (11/25):** 52.20% — $2/$12, 56s latency
- **#4 Gemini 2.5 Pro:** 50.59% — $1.25/$10, 27s latency
- **#5 GPT 5.2:** 49.75% — $1.75/$14, 157s latency
- **#6 GPT 5:** 49.63% — $1.25/$10, 58s latency
- **#7 Claude Opus 4.5 (Thinking):** 49.16% — $5/$25, 61s latency
- **#8 Claude Opus 4.6 (Thinking):** 49.13% — $5/$25, 156s latency
- **#9 Claude Opus 4.6 (Nonthinking):** 48.24% — $5/$25, 4s latency
- **#10 o3:** 47.29% — $2/$8, 18s latency
- 40 total systems tested
- MedScribe (documentation): 88% accuracy vs MedCode's ~56%
- NOTE: Top model is Gemini 3 Flash, NOT Gemini 3.1 Pro Preview (the LinkedIn post was about a later update)
- Best budget AND best speed likely Gemini 3 Flash too

### Key Findings
- Models good at: physical conditions (diabetes E11.9, hypertension I10, acute kidney failure N17.9)
- Models bad at: mental health (F32.A depression), Z codes
- Primary failure: completely MISSING diagnoses, not mislabeling specificity
- Primary > secondary diagnosis accuracy
- No model consistently leads across top 10 codes → brittle generalization
- Even category-level evaluation shows poor performance

### The Story
- Clinical documentation consumes 2x the time doctors spend with patients
- Leading cause of physician burnout
- ~30% of practitioners now use AI scribes
- AI excels at unstructured narrative (documentation) but struggles with structured rule-based reasoning (coding)
- Coding errors → claim denials → lost hospital revenue
- Real-world impact: nearly half of AI-assigned codes could be wrong

### Vals.ai Brand Voice (from LinkedIn)
- Precise, data-forward: lead with specific numbers and rankings
- Balanced: highlight strengths AND weaknesses
- Congratulatory toward model makers
- Comparative: position models against each other
- Accessible technical: explain benchmarks in plain language
- Cost-aware: mention cost per test
- Structure: sections, bullet points, clear hierarchy
