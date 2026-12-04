# 🛡️ Scam Alert for Seniors

**Human-Centered SMS Fraud Detection & Plain-Language Safety Advisor for Elderly Citizens**

[![Local%20Scam%20Catch%20Rate](https://img.shields.io/badge/Local%20Scam%20Catch%20Rate-100%25%20(6%2F6)-059669?style=flat-square)](#)
[![Live%20Demo](https://img.shields.io/badge/Live%20Web%20App-GitHub%20Pages-1d4ed8?style=flat-square)](https://muhammadfarshi.github.io/ScamAlert-For-Seniors/)
[![Python](https://img.shields.io/badge/Python-scikit--learn%20%7C%20Naive%20Bayes-f59e0b?style=flat-square)](#)

> *"I was a school headmaster for 32 years. I taught hundreds of students. But this tiny phone makes me feel like an illiterate child who cannot even read a letter safely."*  
> — **K. Ramanathan (68)**, Retired Headmaster, Kozhikode

---

## 📌 Project Overview

**Scam Alert for Seniors** is a Design Thinking mini-project engineered to protect Indian senior citizens (aged 60+) from SMS phishing, utility disconnection extortion, fake courier fees, and lottery fraud.

While off-the-shelf spam classifiers achieve **98.48% accuracy** on legacy Western datasets (UCI SMS Spam Collection, 2011), they fail catastrophically on modern Indian regional threats (e.g., failing a ₹49 courier UPI extortion SMS with only **13.6% spam probability**). By pairing **4 qualitative senior interviews** with a custom **Universal Semantic Tokenizer** and an asymmetric risk threshold (`0.30`), Version 2 achieves **100% detection on held-out local Indian scam SMS**, cuts UCI false negatives by **28.6%**, and replaces technical probabilities with calm, actionable bilingual guidance (**English + Malayalam**) plus a **Dial 1930** National Cyber Crime Helpline prompt.

---

## 👥 Team & Contributions

| Team Member | GitHub | Key Contributions |
| :--- | :--- | :--- |
| **Muhammad Farsheen KV** | [@muhammadfarshi](https://github.com/muhammadfarshi) | Field interviews (Users 1 & 2); curated local Indian scam corpus (`local_scams.csv`); exploratory data analysis & Baseline Model V1 pipeline; demo video narration (Scenes 1–2). |
| **Sana Fathima Sidheeque** | [@sanafathimasidheeque](https://github.com/sanafathimasidheeque) | Field interviews (Users 3 & 4); Empathy Map, POV & HMW synthesis; Universal Semantic Tokenizer (`V2`) & senior-friendly UI; demo video narration (Scenes 3–5). |

---

## 🧠 The 5-Stage Design Thinking Journey

### 1. Empathise (`01_Empathise/`)
We conducted in-depth interviews with 4 senior citizens across Kerala and synthesized an Empathy Map highlighting a core human insight: **seniors do not fall for scams out of greed—they fall prey to manufactured panic and dread of losing essential services**, compounded by hesitation to bother busy working children.
- **K. Ramanathan (68, Kozhikode):** Almost entered his NetBanking OTP after a fake SBI KYC blockage SMS; only paused to look for his reading glasses.
- **Nabeesa Ummer (72, Perinthalmanna):** Targeted by a ₹50,000 KBC lottery trap demanding a ₹2,500 advance processing fee.
- **George Varghese (65, Thrissur):** Panicked over a *"power cutoff tonight at 9:30 PM"* electricity extortion threat.
- **Fathima Beevi (70, Palakkad):** Anxious about fake PAN card deactivation alerts; reluctant to disturb her children at work.

### 2. Define (`02_Define/`)
- **Point-of-View (POV):** Elderly Indian citizens relying on mobile SMS need an immediate, plain-language way to verify whether an urgent message is fraudulent before acting on it, because they trust institutional names, dread administrative disruption (blocked pension or power cutoff), and feel embarrassed asking adult children for help.
- **How Might We (HMW):** *How might we warn senior citizens about scam SMS in clear, reassuring words they understand and act on immediately, without causing panic or technical confusion?*
- **Top 3 Clues Missed by Seniors:**
  1. Obfuscated/shortened links & malicious `.apk` downloads (`bit.ly/sbi-kyc`, `sbi-yono.apk`).
  2. Artificial deadlines & urgency windows (*"tonight at 9:30 PM"*, *"within 24 hours"*).
  3. Personal 10-digit mobile numbers (`+91-98...`) & unsolicited micro-fees (₹10–₹2,500).

### 3. Ideate & 4. Prototype (`04_Notebook/`)
Standard `CountVectorizer + MultinomialNB` (Version 1) suffers from geographic and temporal dataset shift because the 2011 UK/Singapore UCI dataset has zero vocabulary for `UPI`, `KYC`, `KSEB`, or `Rs`.

To generalize across unseen scams without overfitting to specific attacker URLs or phone numbers, **Version 2** introduces a regex-based **Universal Semantic Tokenizer** ahead of vectorization and folds 50% (6 messages) of the local corpus into training while holding out 50% (6 messages) for strict evaluation:

| Semantic Token | Pattern Abstracted | Examples Intercepted | Protection Purpose |
| :--- | :--- | :--- | :--- |
| **`TOKEN_URL`** | Web links & APKs (`http`, `bit.ly`, `.apk`) | `bit.ly/sbi-kyc`, `sbi-yono.apk` | Neutralizes spoofed domain variations |
| **`TOKEN_PHONE`** | Indian 10-digit & `+91` mobile numbers | `+91-9876543210`, `9447123456` | Catches rogue officer callback traps |
| **`TOKEN_AMOUNT`** | Currency lures & extortion fees (`Rs`, `₹`) | `Rs 49`, `Rs 1480`, `₹50,000` | Flags coercive fees & lottery bait |
| **`TOKEN_CODE`** | Account refs, OTPs, & transaction IDs | `A/C 45892301`, `OTP: 789123` | Shields banking & pension credentials |

### 5. Test & Iterate (`05_Final/`)
Testing with seniors (K. Ramanathan & Nabeesa Ummer) showed they ignored percentage probabilities (`99.8% spam`) but immediately trusted a bold **STOP** action card. Based on their feedback, we added:
- **3 Clear Actions:** (1) Do not click any link or call back, (2) Never share bank codes or OTPs, (3) **Pause & Call Your Family First!**
- **Bilingual Support (Malayalam):** *"ഇതൊരു വ്യാജ സന്ദേശമാണ് (Scam Trap). ലിങ്കിൽ തൊടരുത്. ഒടിപിയോ ബാങ്ക് വിവരങ്ങളോ ആരോടും പറയരുത്. സംശയമുണ്ടെങ്കിൽ 1930 നമ്പറിൽ വിളിക്കുക."*
- **24×7 Emergency Strip:** Prominent **National Cyber Crime Helpline: Dial 1930**.

---

## 📊 Model Performance: Version 1 vs. Version 2

Evaluated on the held-out 20% UCI test partition (**1,115 SMS**, including **149 spam**) and 6 unseen real Indian scam SMS:

| Metric | Version 1 (Baseline) | Version 2 (Semantic Tokenizer) | Impact |
| :--- | :---: | :---: | :--- |
| **UCI Test Accuracy** | 98.48% | **98.83%** | +0.35% overall accuracy |
| **Spam Precision** | 97.83% | **97.89%** | Maintained low false-alarm rate |
| **Spam Recall** | 90.60% | **93.29%** | **+2.69%** higher scam recall |
| **F1-Score** | 0.9408 | **0.9553** | +0.0145 balanced score |
| **UCI Scams Missed (False Negatives)** | 14 / 149 | **10 / 149** | **28.6% reduction** in missed scams |
| **UCI False Alarms (False Positives)** | 3 / 966 | **3 / 966** | Preserves trust in genuine bank alerts |
| **Local Indian Scams Caught** | 5 / 6 (83.3%) | **6 / 6 (100.0%)** | Catching courier, KSEB, KYC & lottery traps |
| **Local Indian Scams Missed** | 1 (Courier ₹49 scam) | **0 (None missed)** | Eliminates critical baseline blindspot |

> **Asymmetric Safety Threshold (`0.30`):** Because a missed scam costs a senior's life savings while a cautious flag only prompts a 2-minute phone call to family, tuning the classification threshold from `0.50` down to `0.30` further reduces UCI missed scams to **9** with only **5** false alarms.

---

## 📂 Repository Structure

```text
ScamAlert-For-Seniors/
├── index.html                           # Rule-based browser UI prototype (GitHub Pages)
├── README.md
├── .gitignore
├── 01_Empathise/
│   ├── interview_notes.md               # Structured field notes from 4 elderly interviews
│   └── empathy_map.md                   # Empathy Map canvas & top 3 selected quotes
├── 02_Define/
│   └── pov_and_hmw.md                   # POV statement, HMW questions & 3 missed scam clues
├── 03_Data/
│   ├── SMSSpamCollection                # UCI SMS Spam Collection (5,574 SMS)
│   └── local_scams.csv                  # 12 curated Indian regional scam SMS (PII redacted)
├── 04_Notebook/
│   └── ScamAlert_Farsheen_Sana.ipynb    # Evaluated Naive Bayes notebook (EDA, V1, V2, 0.30 tuning)
├── 05_Final/
│   ├── ScamAlert_Farsheen_Sana_Demo.mp4 # 1080p narrated walkthrough demo video (1m 13s)
│   ├── ScamAlert_Farsheen_Sana_Report.pdf/.html/.md   # 4-page Design Thinking project report
│   ├── ScamAlert_Farsheen_Sana_Slides.pdf/.html/.md   # 6-slide presentation deck
│   ├── demo_video_script.md             # Dual-speaker timed presentation script
│   └── interactive_demo.html            # Standalone rule-based senior-friendly UI prototype
└── _scripts/                            # Reproducible automation scripts for audio, frames & MP4
    ├── gen_audio.py
    ├── generate_video_scenes_html.py
    ├── render_frames.py
    ├── refine_scenes.py
    ├── build_demo_video.py
    └── encode_final_video.py
```

---

## 🚀 Exploring & Running the Project

1. **Try Live UI Prototype Online:** Visit https://muhammadfarshi.github.io/ScamAlert-For-Seniors/ to preview the senior-accessible browser checker. *(Note: Both [`index.html`](index.html) and [`05_Final/interactive_demo.html`](05_Final/interactive_demo.html) are client-side **rule-based prototypes** using fixed semantic-token weights rather than running the Python `MultinomialNB` model; the reported accuracy, catch rate, and tuned `0.30` threshold validate the notebook classifier in step 4, not the browser prototype's verdicts.)*
2. **Watch the Demo Video:** Open [`05_Final/ScamAlert_Farsheen_Sana_Demo.mp4`](05_Final/ScamAlert_Farsheen_Sana_Demo.mp4) for a narrated 1080p walkthrough of the research, failure analysis, tokenizer architecture, and senior warning UI.
3. **Run Offline Rule Prototype Locally:** Open [`index.html`](index.html) or [`05_Final/interactive_demo.html`](05_Final/interactive_demo.html) directly in any browser to test sample SMS messages and preview the bilingual STOP warning interface.
4. **Run the Evaluated ML Notebook:** Open [`04_Notebook/ScamAlert_Farsheen_Sana.ipynb`](04_Notebook/ScamAlert_Farsheen_Sana.ipynb) in Google Colab or Jupyter (`pandas`, `scikit-learn`, `matplotlib`, `seaborn`) and execute all cells against `03_Data/` to reproduce the reported Naive Bayes evaluation metrics.
5. **Read the Report & Slides:** View [`05_Final/ScamAlert_Farsheen_Sana_Report.pdf`](05_Final/ScamAlert_Farsheen_Sana_Report.pdf) and [`05_Final/ScamAlert_Farsheen_Sana_Slides.pdf`](05_Final/ScamAlert_Farsheen_Sana_Slides.pdf).

---

## ⚠️ Known Limitations

- **Romanized Malayalam (Manglish):** Code-mixed SMS messages require localized phonetic embeddings or regional slang corpora beyond standard regex patterns.
- **Non-SMS Channels:** WhatsApp voice notes, image-based screenshots, and spoofed caller-ID phone calls fall outside text-only SMS classification.
- **Concept Drift:** Emerging scam templates require periodic retraining with updated community-reported fraud examples.

---

## 📚 Dataset Citation & AI-Use Statement

- **Dataset Citation:** Almeida, T. & Hidalgo, J. (2011). *SMS Spam Collection* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CC84
- **AI-Use Statement:** *AI used for: Antigravity AI (code error debugging, table formatting, report layout assistance, slide deck structuring, and demo video scene/narration assembly).*
