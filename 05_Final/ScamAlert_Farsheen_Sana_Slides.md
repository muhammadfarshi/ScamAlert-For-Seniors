# Scam Alert for Seniors – 6-Slide Pitch Deck (Outline & Script)

**Course:** 25ESHS01 Design Thinking | B.Tech CSE, Semester III  
**Team Members:** Muhammad Farsheen KV & Sana Fathima Sidheeque  

---

### Slide 1: Title & Hook
- **Title:** Scam Alert for Seniors
- **Subtitle:** A human-centered machine learning tool designed to protect elderly citizens from mobile SMS fraud.
- **Team:** Muhammad Farsheen KV & Sana Fathima Sidheeque (B.Tech CSE, Sem III)
- **The Hook:** *"I taught for 32 years... but this tiny phone makes me feel like an illiterate child who cannot even read a letter safely."*

---

### Slide 2: Empathise & Define
- **Who we spoke to:** 4 elderly citizens (65-72 years old) in Kozhikode, Malappuram, Thrissur, and Palakkad.
- **Key Findings:** Seniors panic due to fear of disruption (pension frozen, power cut) and feel embarrassed asking busy children.
- **Point of View (POV):** Seniors need an immediate, plain-language way to verify urgent SMS because they trust authority and dread asking family for help.
- **3 Clues Missed:** Obfuscated web links (`.apk`, `bit.ly`), manufactured urgency (`tonight at 9:30 PM`), and small processing fees.

---

### Slide 3: Prototype Version 1 & The Blindspot
- **Baseline Model:** CountVectorizer + Multinomial Naive Bayes trained on 5,574 UCI SMS Spam Collection messages (80/20 split).
- **Benchmark Performance:** 98.48% Accuracy, 90.60% Recall, 14 Scams Missed.
- **The Local Blindspot:** Tested on real Indian scams (`local_scams.csv`).
- **Critical Failure:** Courier customs fee scam (*"Pay Rs 49 delivery fee via UPI"*) classified as HAM (13.6% spam prob).
- **Root Cause:** The 2011 UK/Singapore dataset has zero awareness of UPI, KYC, Aadhaar, and delivery fee extortion.

---

### Slide 4: Ideate & Version 2 Design
- **Core Link:** *“Users told us they panic at links, money amounts, phone numbers, and urgent deadlines, so we replaced them with universal semantic tokens (`TOKEN_URL`, `TOKEN_PHONE`, `TOKEN_AMOUNT`, `TOKEN_CODE`) and folded 50% of real local scams into the training set.”*
- **Tokenization:** Regex normalizer captures fraud patterns rather than specific web domains.
- **Domain Adaptation:** Incorporated real Indian scams to bridge the geographic gap.

---

### Slide 5: Fair Comparison (V1 vs V2)
- Tested on identical test datasets (1,115 UCI + 6 local scams).
- **Accuracy:** 98.48% &rarr; 98.83%
- **Spam Recall:** 90.60% &rarr; 93.29% (+2.69% catch rate)
- **Scams Missed:** Dropped from 14 to 10 (28.6% relative drop).
- **Local Scams Caught:** 83.3% &rarr; 100% (Courier scam caught!).
- **Threshold Tuning (0.3):** Prioritizes senior safety by catching 94% of scams.

---

### Slide 6: User Testing & Senior Warning UI
- **Live User Tests:** Ramanathan (68) and Nabeesa (72).
- **User Reaction:** High contrast "STOP!" cue brought immediate calm.
- **Design Iteration:** Added bilingual Malayalam guidance (*"ഇതൊരു വ്യാജ സന്ദേശമാണ്"*) and an explicit **"PAUSE & CALL YOUR FAMILY"** reassurance line.
- **Citation:** Almeida & Hidalgo (2011). SMS Spam Collection.
- **AI Disclosure:** Antigravity AI used for code debugging & slide structuring.
