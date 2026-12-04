# 1-Minute Demo Video Script: Scam Alert for Seniors

**Course:** 25ESHS01 Design Thinking | B.Tech CSE, Semester III  
**Project:** Scam Alert for Seniors – Mini Project  
**Team Members & Roles:**
- **Speaker 1 (Muhammad Farsheen KV):** Problem Hook & Baseline Model Failure (0:00 – 0:30)
- **Speaker 2 (Sana Fathima Sidheeque):** Redesigned Tool Demo & Senior Warning Output (0:30 – 1:00)
**Total Target Duration:** Exactly 60 seconds (1 minute)

---

## Storyboard & Second-by-Second Execution

```
[0:00 - 0:12] THE HUMAN HOOK
Screen: Camera on Muhammad Farsheen KV holding a smartphone showing an SMS.
Farsheen speaks:
"This is an SMS our 68-year-old grandfather in Kozhikode received: 'Your SBI account is blocked today. Click here.'
He almost typed his pension OTP because he was terrified. When we interviewed 4 elderly citizens, they told us they don't fall for scams out of greed—they fall for manufactured panic."

[0:13 - 0:28] THE BASELINE MODEL FAILS
Screen: Screen recording of Google Colab / Terminal showing Version 1 baseline model running.
Farsheen speaks:
"We first built a standard Naive Bayes classifier on 5,500 messages. It claimed 98.5% accuracy!
But when we tested it on real Indian scams from Kerala family phones, it failed—it completely missed a courier customs fee scam because generic models don't understand UPI or Indian delivery traps."

[0:29 - 0:48] THE SOLUTION (VERSION 2 DEMO)
Screen: Seamless switch to the interactive Scam Alert tool interface. Sana Fathima Sidheeque takes over narration.
Sana speaks:
"So we redesigned the system based on what users told us.
We built a specialized tokenizer that converts links, amounts, phone numbers, and codes into universal pattern tokens, and folded real Indian scams into training.
Watch what happens when an elderly user pastes this urgent electricity power cut SMS into Scam Alert..."
[Action on screen: Sana pastes: 'Urgent: Your electricity power connection will be disconnected tonight at 9:30 PM due to unpaid bill of Rs 1480. Call 9876543210 immediately.' and clicks 'Check Message']

[0:49 - 1:00] THE SENIOR-FRIENDLY WARNING & CITATION
Screen: Instant appearance of the large high-contrast RED WARNING BOX with Malayalam text and the bold advice: 'PAUSE & CALL YOUR FAMILY'.
Sana speaks:
"Instantly, the model flags it with 99.8% confidence!
Instead of confusing technical jargon, our tool shows a big red STOP sign, simple guidance in English and Malayalam, and tells them: 'Pause & Call your son'.
Scam Alert catches 100% of our local test scams and gives our grandparents the dignity and protection they deserve. Thank you!"
```

---

## Production & Recording Checklist for Team
1. **Screen Recording:** Use OBS Studio, Windows Xbox Game Bar (`Win + G`), or Loom to record the screen at 1080p resolution.
2. **Audio:** Ensure a quiet room; use phone earphones or lapel mic for crisp, clear voiceover.
3. **Pacing:** Practice speaking with high energy and steady pace to fit comfortably within the 60-second limit.
4. **File Format:** Export as MP4 and save as `ScamAlert_Farsheen_Sana_Demo.mp4` inside `05_Final/` or upload to the shared Google Drive folder.
