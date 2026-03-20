# Vals.ai Head of Content — DRAFT DELIVERABLES

> Note: Part 1 (Writing Sample & Portfolio) requires Jay's own previously published work + portfolio links. These drafts cover Parts 2, 3, and the Bonus.

---

## PART 2: Communications Exercise — MedCode Benchmark

### LinkedIn Post (Enterprise Buyers)

---

**We're releasing MedCode — the first real-world benchmark for AI medical coding.**

Clinical documentation already consumes twice the time doctors spend with patients. About 30% of healthcare organizations now use AI scribes. But here's the question nobody's been able to answer: how well do these systems actually perform on the tasks that matter most?

Working with Harvard Medical School and Protege, we built MedCode to find out. Using 2,755 real, de-identified diagnosis codes annotated by certified professional coders, we evaluated whether AI models can accurately assign ICD-10-CM codes — the foundation of medical billing.

**Here's what we found:**

📝 On clinical documentation, models perform well. GPT 5.1 leads at 88% accuracy.

💊 On medical coding, they struggle. The best model — Gemini 3 Flash — hits just 55.9%.

That gap matters. Medical coding errors don't just create administrative headaches — they lead to claim denials and lost revenue. A system performing at 55% means nearly half of all assigned codes could be wrong.

The pattern is telling:
→ Models handle physical conditions like diabetes and hypertension reasonably well
→ But they struggle significantly with mental health diagnoses and complex categories
→ The primary cause of failure isn't mislabeling — it's completely missing diagnoses

For healthcare organizations evaluating AI solutions: this is the kind of independent, rigorous testing that should inform your procurement decisions. Not marketing claims. Not self-reported benchmarks. Real-world performance on real clinical data.

Full results and methodology: [link to MedCode benchmark page]

#AIinHealthcare #MedicalCoding #HealthcareAI #Benchmarks

---

### X Post / Thread (AI Researchers + Tech Enthusiasts)

---

**Post 1 (Hook):**
AI can write clinical notes at 88% accuracy.

But ask it to code a diagnosis? 55%.

We just released MedCode — the first rigorous benchmark for AI medical coding, built with @harvardmed and @withprotege. Here's why the gap matters 🧵

**Post 2:**
Medical coding is one of healthcare's most complex tasks: tens of thousands of ICD-10 codes, each with detailed rules for sequencing, modifiers, and payer-specific requirements.

We tested 40 models on 2,755 real diagnosis codes from de-identified patient records.

**Post 3:**
The results:

📊 Best model: Gemini 3 Flash at 55.9%
📊 GPT 5.1: 52.7%
📊 Most models cluster in the 49-52% range

For context: a 55% accuracy rate means nearly half of all codes could be wrong — directly impacting billing and patient care continuity.

**Post 4:**
The interesting part: where models fail.

✅ Physical conditions (diabetes, hypertension): relatively strong
❌ Mental health diagnoses (depression F32.A): significantly worse
❌ Z codes (health status factors): poor across the board

No model consistently leads across the top 10 most frequent codes → brittle generalization, not robust clinical understanding.

**Post 5:**
The biggest finding: models aren't getting codes slightly wrong. They're completely missing diagnoses.

Even at the category level (ignoring specificity), performance stays poor. The failure mode is omission, not imprecision.

**Post 6:**
The 88% → 55% gap between documentation and coding reveals something fundamental about current LLMs:

They excel at unstructured, narrative tasks.
They struggle with structured, rule-based reasoning.

This has implications far beyond healthcare.

**Post 7:**
MedCode is live on Vals AI, alongside MedScribe (our clinical documentation benchmark).

Both use real patient data, annotated by certified professionals, with no AI in the labeling pipeline.

Full methodology + interactive results → [link]

---

## PART 3: Video Script — MedCode

**Target audience:** Healthcare executives, health-tech decision-makers, and AI practitioners evaluating clinical AI systems.

**Format:** Presenter-to-camera (Rayan or team member), intercut with on-screen data visualizations pulled directly from the MedCode benchmark page. Clean, professional — similar to the Vibe Code Bench video but with a clinical aesthetic.

**Duration:** ~60 seconds

---

### Script

[OPEN: Screen recording — ICD-10-CM code lookup scrolling rapidly. Thousands of codes flying past.]

**"There are tens of thousands of medical diagnosis codes. Every hospital stay needs the right ones — or claims get denied and revenue disappears."**

[Cut to presenter, center frame]

**"Thirty percent of healthcare organizations already use AI for clinical documentation. But coding? That's the part nobody's tested. Until now."**

**"Working with Harvard Medical School and Protege, we built MedCode — 2,755 real diagnosis codes from de-identified patient records, each independently annotated by two certified professional coders."**

[Cut to on-screen leaderboard from MedCode benchmark page]

**"We ran 40 models. The best — Google's Gemini 3 Flash — scored 55.9%. GPT 5.1 hit 52.7%. Most models clustered between 49 and 52%."**

[Visual: MedCode accuracy chart showing the tight cluster]

**"For context — on MedScribe, our documentation benchmark, models score 88%. On coding? 55. That's a 33-point gap."**

[Visual: Side-by-side bar — 88% green vs 56% red]

**"And when we dug into *where* models fail, it got worse."**

[Visual: ICD-10 chapter heatmap]

**"Diabetes, hypertension, kidney failure — models handle those. But mental health diagnoses like depression? Accuracy collapses. And Z codes — factors influencing health status — poor across the board."**

**"The critical finding: models aren't mislabeling codes. They're completely missing diagnoses. Even at the category level — ignoring specificity entirely — performance stays poor."**

[Cut back to presenter, direct to camera]

**"AI is ready to tell the story of what happened to a patient. It is not ready to do the structured, rule-based coding that billing depends on. That gap is where the opportunity lives — and MedCode is how we measure who's closing it."**

[End card: Vals AI logo + "MedCode & MedScribe — live at vals.ai" + Harvard Medical School & Protege partner logos]

---

### Visual / Format Notes
- **Style:** Clean, minimal motion graphics — clinical whites, subtle blue accents. Data visualizations pulled directly from the MedCode benchmark page (leaderboard, chapter heatmap, precision chart) for authenticity.
- **Key data moments (4):**
  1. Leaderboard showing the 40-model ranking (Gemini 3 Flash → GPT 5.1 → cluster)
  2. MedScribe 88% vs MedCode 56% side-by-side comparison
  3. ICD-10 chapter heatmap showing mental health (F) and Z-code drops
  4. Precision pass rate chart showing category-level failure
- **Presenter:** On-camera (Rayan or team member), direct address, conversational authority — walks toward camera at open similar to Vibe Code Bench
- **Pacing:** Deliberate pauses on the three key stats: 55.9%, the 33-point gap, and the "completely missing diagnoses" finding
- **Music:** Subtle, modern, slightly clinical — builds tension through the findings, resolves at "opportunity"
- **No stock hospital B-roll** — all visuals are data-driven (benchmark screenshots, charts, code scrolling). This reinforces Vals' identity as a data company, not a healthcare company.
- **Total word count:** ~210 words of narration at natural pace ≈ 60 seconds

---

## BONUS: Market Research

**What's working in this space:** The AI benchmarking content that performs best follows a "launch day + deep dive" cadence — quick comparative results for the news cycle (X threads, LinkedIn announcements), followed by detailed methodology write-ups for credibility. Leaderboard-style content drives repeat traffic and social sharing. Video content in this space is underdeveloped — most competitors rely on blog posts and Twitter threads, making short-form video a genuine differentiator when done well. The most engaging content frames benchmark results as narratives with stakes ("models fail at X") rather than dry performance tables.

**Vals AI's position:** Vals occupies a strong and increasingly important niche — the independent, industry-specific benchmarking layer that enterprise buyers and researchers both trust. With 4,700+ LinkedIn followers and partnerships with institutions like Harvard Medical School, the credibility foundation is solid. The breadth of benchmarks (finance, legal, healthcare, coding, education) creates a moat that general-purpose leaderboards like Chatbot Arena can't match. The brand voice is already well-calibrated: data-forward, balanced, and precise without being inaccessible.

**One opportunity:** Vals should invest in building a **"benchmark day" media machine** — creating a repeatable, multi-format launch playbook for every new benchmark. Right now, content distribution seems concentrated on LinkedIn and X. Adding a short email newsletter (even bi-weekly) that curates benchmark highlights and model movements would build a direct-to-reader channel independent of social algorithms. This also creates a natural pipeline for media relationships — journalists covering AI for healthcare, finance, or legal verticals would subscribe for the same reason enterprise buyers do: independent, rigorous analysis they can cite. The newsletter becomes both a distribution channel and a press asset.

---

*Drafts ready for Jay's review. Part 1 still needs Jay's own writing sample and portfolio links.*
