# Scam Alert for Seniors – Design Thinking Mini Project Report
**Course:** 25ESHS01 Design Thinking | B.Tech CSE, Semester III  
**Team Members:**  
1. **Muhammad Farsheen KV**  
2. **Sana Fathima Sidheeque**  

---

## 1. User and problem
Senior citizens (aged 60+) in India are increasingly vulnerable to digital SMS fraud. We interviewed 4 elderly citizens:
- K. Ramanathan (68, Retired Headmaster, Kozhikode): Panics at SBI account blockage threats; almost shared OTP.
- Nabeesa Ummer (72, Homemaker, Perinthalmanna): Targeted by Rs 50,000 KBC lottery scam demanding Rs 2,500 advance fee.
- George Varghese (65, Retired Clerk, Thrissur): Pressured by an electricity cutoff notice at 9:30 PM.
- Fathima Beevi (70, Pensioner, Palakkad): Anxious over fake PAN card deactivation notices; hesitant to bother busy children.

**Strongest Quote:** *"I was a school headmaster for 32 years... But this tiny phone makes me feel like an illiterate child who cannot even read a letter safely."* — K. Ramanathan (68)

**POV Statement:** Elderly Indian citizens relying on mobile SMS need an immediate, plain-language way to verify whether an urgent message is fraudulent before acting on it, because they trust institutional names, dread administrative blockage, and feel embarrassment asking busy adult children for help.

**HMW Question:** How might we warn senior citizens about scam SMS in clear, reassuring words they understand and act on immediately, without causing panic or technical confusion?

**3 Scam Clues Seniors Missed Most:**
1. Obfuscated / Shortened Web Links (`[LINK]`, `.apk` downloads).
2. Manufactured Urgency & Deadlines (*"tonight by 9:30 PM"*, *"within 24 hours"*).
3. Personal Mobile Numbers & Unsolicited Advance Fees (Rs 10–Rs 2,500).

---

## 2. Data
We utilized the UCI SMS Spam Collection (Almeida & Hidalgo, 2011), containing 5,574 messages (4,827 ham, 747 spam). Spam messages average 138.9 characters vs 71.5 for ham, focusing on verbs like *call*, *claim*, *prize*, and *urgent*. Additionally, we curated 12 authentic local Indian scam messages (`local_scams.csv`) with PII redacted, splitting them 50% for training and 50% for testing.

---

## 3. Version 1 (Baseline Model)
A standard CountVectorizer + Multinomial Naive Bayes model was trained on an 80/20 train/test split of UCI data.
- **Accuracy:** 98.48% | **Spam Recall:** 90.60% | **Precision:** 97.83%
- **Scams Missed (False Negatives):** 14 / 149 on UCI test set.
- **Local Test Scams Missed:** 1 / 6 (16.7%). It completely missed a courier delivery customs fee scam (p=13.6% spam) because the 2011 UK dataset lacked modern Indian delivery and UPI payment terms.

---

## 4. Design change and why
*“Users told us they panic at links, money amounts, phone numbers, and urgent deadlines, so we changed the text representation to replace specific URLs, phone numbers, codes, and currency amounts with generalized tokens (`TOKEN_URL`, `TOKEN_PHONE`, `TOKEN_AMOUNT`, `TOKEN_CODE`) and folded half of our real local scam examples into the training set.”*

---

## 5. Version 1 vs 2 table

| Metric | Version 1 (Baseline) | Version 2 (Redesigned) | Improvement Impact |
|:---|:---|:---|:---|
| **Accuracy** | 98.48% | **98.83%** | +0.35% |
| **Spam Precision** | 97.83% | **97.89%** | +0.06% |
| **Spam Recall** | 90.60% | **93.29%** | +2.69% higher catch rate |
| **F1-Score** | 0.9408 | **0.9553** | +0.0145 |
| **UCI Scams Missed (FN)** | 14 / 149 | **10 / 149** | 28.6% relative reduction |
| **UCI False Alarms (FP)** | 3 / 966 | **3 / 966** | Unchanged (high user trust) |
| **Local Scams Caught** | 5 / 6 (83.3%) | **6 / 6 (100.0%)** | 100% catch rate on Indian scams |
| **Local Scams Missed** | 1 (Courier scam) | **0 (None missed!)** | Flawless protection |

**Threshold Exploration:** Lowering the threshold to 0.3 reduces missed scams to 9 with only 5 false alarms, providing optimal asymmetric protection for seniors.

---

## 6. User test and iteration
Tested with K. Ramanathan (68) and Nabeesa Ummer (72). They appreciated the clear "STOP" warning and requested regional language guidance and explicit reassurance to contact family.
- **Changes made:** Added Malayalam safety advice (*"ഇതൊരു വ്യാജ സന്ദേശമാണ്. പണം നൽകരുത്"*) and a prominent **"PAUSE & CALL YOUR FAMILY"** instruction.

---

## 7. Limitations
- Romanized Malayalam (Manglish) requires localized phonetic NLP embeddings.
- Zero-day semantic shifts require periodic fine-tuning.
- WhatsApp voice notes and fake screenshots are outside SMS text scope.

---

## 8. Dataset citation
Almeida, T. & Hidalgo, J. (2011). *SMS Spam Collection* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CC84

---

### Individual Member Contributions
- **Muhammad Farsheen KV:** Conducted user interviews with User 1 & 2; compiled local scam corpus; built Baseline V1 pipeline and exploratory data analysis.
- **Sana Fathima Sidheeque:** Conducted user interviews with User 3 & 4; synthesized Empathy Map & POV; implemented Version 2 regex tokenization & senior-friendly UI.

**AI-Use Statement:**  
*AI used for: Antigravity AI (code debugging, formatting tables, report layout assistance, and slide deck structuring).*
