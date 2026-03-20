# Vals.ai — Head of Content Take-Home Assignment
**Submitted by: Jay Franks**

---

## Part 1: Writing Sample & Portfolio

### Writing Sample

> *Jay — you'll need to provide your own published piece here. Below are some suggestions from your existing work that would be strong candidates:*

**Recommended options:**
1. **XRP Australia 2026 community article** (if published) — demonstrates ability to translate complex blockchain/financial tech into engaging community content
2. **BeginnerAI newsletter content** — shows ability to explain AI concepts to a non-technical audience
3. **AI Builder content strategy** — demonstrates strategic content thinking at scale

**For the description, frame it like:**

*"This piece was written to [purpose — e.g., 'bridge the gap between technical AI developments and practical business applications for growth-focused marketers']. The target audience was [audience — e.g., 'AI-curious marketers and small business owners exploring automation']. I drafted and edited the piece independently, drawing on interviews with practitioners and my own experience building AI-powered marketing systems."*

### Portfolio

**Include links to:**
- LinkedIn: linkedin.com/in/jarrod-frankel
- X/Twitter: @j_in_marketing
- BeginnerAI Newsletter (2,000+ subscribers)
- SM Marketing website: smmarketing.xyz
- Any published articles or campaign case studies

---

## Part 2: Communications Exercise — MedCode Benchmark

### Research Summary (for Jay's context — don't include in submission)

**What MedCode is:**
- A benchmark evaluating whether AI models can accurately assign ICD-10-CM medical diagnosis codes from real de-identified patient records
- Built in collaboration with Protege and Harvard Medical School
- Dataset: 2,755 primary and secondary diagnosis codes across full hospitalization stays
- Annotated by two certified professional coders per sample

**Key findings:**
- Best model: Gemini 3.1 Pro Preview at ~56% accuracy
- GPT 5.1 close behind at ~53%
- Models perform well on physical conditions (diabetes, hypertension) but struggle with mental health diagnoses
- Even at category-level evaluation, models perform poorly — indicating they completely miss diagnoses rather than just miscoding specificity
- 88% accuracy on documentation (MedScribe) vs 55% on coding (MedCode) = massive gap
- Real-world impact: ~45% of codes could be wrong → claim denials, lost revenue, care continuity issues

**Vals.ai brand voice (from LinkedIn analysis):**
- Precise, data-first, but accessible
- Leads with results, then provides context
- Uses specific numbers and model names
- Acknowledges good work ("Congrats to the team")
- Highlights implications for enterprise buyers
- Structured: performance summary → key insight → deeper analysis
- Tone: authoritative but not academic; informative but not dry

---

### LinkedIn Post

**[Target audience: Enterprise buyers — healthcare CIOs, CTOs, VPs of Engineering, Health IT leaders]**

---

We're releasing MedCode, a new benchmark measuring whether AI can handle one of healthcare's most error-prone processes: medical coding.

Built with Protege and Harvard Medical School using real, de-identified patient records and expert annotations from certified professional coders, MedCode evaluates AI's ability to assign ICD-10-CM diagnosis codes across full hospitalization stays.

The results reveal a critical gap in AI readiness:

📝 Documentation (MedScribe): 88% accuracy — AI scribes are genuinely useful
💻 Medical Coding (MedCode): 55% accuracy — nearly half of all codes could be wrong

That gap matters. Coding errors don't just affect billing — they cascade into claim denials, lost revenue, and care continuity breakdowns. With tens of thousands of ICD-10 codes, each governed by complex rules that vary by payer, jurisdiction, and patient demographics, this task pushes current AI systems to their limits.

Key findings:

→ Gemini 3.1 Pro Preview leads at 56%, but its advantage narrows at the individual code level — suggesting surface-level pattern matching, not deep clinical understanding
→ Models handle physical conditions well (diabetes, hypertension) but struggle significantly with mental health diagnoses
→ Most errors come from completely missing a diagnosis, not miscoding its specificity

For healthcare organizations adopting AI coding systems: this is the first rigorous, real-world assessment of where these tools actually stand. The technology shows promise for documentation support, but medical coding requires a level of structured reasoning that current models haven't cracked.

Independent evaluation isn't optional — it's essential.

Full results → [link]

#HealthcareAI #MedicalCoding #AIBenchmarks #HealthIT #ValsAI

---

### X/Twitter Post (Thread)

**[Target audience: AI researchers at foundation model labs + broader tech enthusiasts]**

---

**Tweet 1 (hook):**

AI scribes can write clinical notes at 88% accuracy.

But ask the same models to *code* those notes? 55%.

We just released MedCode — the first real-world benchmark for AI medical coding. Here's why this gap matters. 🧵

**Tweet 2 (what it is):**

MedCode evaluates whether AI can assign ICD-10-CM diagnosis codes from real de-identified patient records.

Built with @Harvard_Med and @withprotege. 2,755 codes. Full hospitalization stays. Expert annotations from certified professional coders.

This isn't synthetic data — it's the real thing.

**Tweet 3 (results):**

Results:
• Gemini 3.1 Pro Preview: 56% (best)
• GPT 5.1: 53%
• Then a cluster at 49-52%

For context: there are tens of thousands of ICD-10 codes with complex, jurisdiction-specific rules. Even category-level accuracy is low.

**Tweet 4 (the interesting finding):**

The most revealing split: physical vs. mental health.

Models handle diabetes (E11.9) and hypertension (I10) reasonably well.

Mental health diagnoses like depression (F32.A)? Most models fail badly. GPT 5.1 is the outlier at 80%.

**Tweet 5 (why it matters):**

The failure mode is telling: models aren't miscoding specificity — they're *completely missing diagnoses*.

This suggests AI excels at unstructured narrative tasks (writing notes) but struggles with structured, rule-based reasoning (assigning codes).

**Tweet 6 (CTA):**

~30% of physicians now use AI scribes. Healthcare orgs are adopting AI coding next.

Without independent benchmarks, there's no way to evaluate what these systems actually get right — or dangerously wrong.

Full MedCode results → [link]

---

## Part 3: Video Script — MedCode Benchmark

### Target Audience
AI-interested general tech audience + healthcare professionals curious about AI adoption. Broader than X/LinkedIn — this should be shareable, engaging, and make someone who doesn't know what ICD-10 codes are understand why this matters.

### Format
Punchy, direct-to-camera style (or voice-over with data visualizations). Fast-paced editing. Think: Vox explainer meets tech product launch. ~55 seconds.

---

### Script (Primary Deliverable)

**[OPEN — fast, attention-grabbing]**

Every time you visit a doctor, someone has to translate what happened into a code.

Not one code. Dozens. From a system of tens of thousands — each with rules that change by state, by payer, by patient.

Get it wrong? The hospital doesn't get paid. The patient's record is inaccurate. Continuity of care breaks down.

**[PIVOT — the AI promise]**

AI is already writing doctors' notes at 88% accuracy. So naturally, everyone's asking: can it code them too?

**[REVEAL — the gap]**

We tested the best AI models in the world on real medical coding. The answer? Not yet.

The best model hit 56%. That means nearly half of all diagnosis codes — wrong.

**[THE INSIGHT — what's actually happening]**

And here's what's interesting: the models aren't making small mistakes. They're *completely missing* diagnoses. They handle diabetes fine. Hypertension, no problem. But mental health conditions? Most models fall apart.

**[CLOSE — the stakes]**

AI scribes are ready. AI coders aren't. And as hospitals rush to adopt these systems, someone needs to measure what's actually working.

That's what we built MedCode to do.

**[END CARD]**

Full results at vals.ai.

---

### Visual Notes (Secondary)

| Timestamp | Visual |
|-----------|--------|
| 0:00-0:05 | Quick montage: hospital hallway, doctor typing, medical charts scrolling |
| 0:05-0:10 | Animated ICD-10 code tree expanding — overwhelming volume of codes |
| 0:10-0:15 | Split screen: ✅ claim approved vs ❌ claim denied — real financial stakes |
| 0:15-0:20 | AI scribe demo — text appearing on screen, 88% accuracy badge |
| 0:20-0:25 | Transition: "But what about coding?" — dramatic pause |
| 0:25-0:35 | Animated leaderboard: models appearing with scores. Gemini 3.1 Pro at top: 56%. Visual emphasis on the gap between 88% and 55% |
| 0:35-0:42 | Side-by-side: physical diagnosis codes (green/passing) vs mental health codes (red/failing) |
| 0:42-0:50 | Hospital adoption montage + headline overlays about AI in healthcare |
| 0:50-0:55 | MedCode logo + vals.ai URL + "Independent AI evaluation for healthcare" |

**Tone:** Urgent but not alarmist. Informative, not preachy. The data speaks for itself — let the 88% vs 55% gap do the emotional heavy lifting.

**Music:** Subtle electronic/ambient — builds tension during the "reveal" section, resolves at the close.

---

*End of submission*
