# 02_Define: Problem Definition, POV, HMW & Clues

**Course:** 25ESHS01 Design Thinking | B.Tech CSE, Semester III  
**Project:** Scam Alert for Seniors  
**Team Members:** Muhammad Farsheen KV & Sana Fathima Sidheeque  

---

## 1. Point-of-View (POV) Statement

> **"An elderly Indian citizen (aged 60+) who relies on mobile SMS for pension alerts, utility bills, and bank updates needs an immediate, plain-language, and trusted way to verify whether an incoming urgent message is fraudulent before acting on it, because they instinctively trust institutional names (SBI, KSEB, Income Tax), dread catastrophic disruption to their basic necessities (blocked bank account, disconnected electricity), and feel deep embarrassment asking busy adult children for help with every digital notification."**

### Breakdown of POV Components:
- **User:** Retired senior citizens (aged 60–75) living in semi-urban and urban communities in India, using budget smartphones with varying degrees of English literacy.
- **Need:** A zero-effort, plain-language decision support mechanism that immediately assesses the threat level of an SMS without requiring technical knowledge or navigation of complex menus.
- **Insight:** Seniors are not duped by ignorance or greed, but by engineered panic and cognitive overload. Fraudsters exploit their deference to authority (banks, electricity boards) and fear of administrative penalties, while their reluctance to bother busy relatives prevents timely verification.

---

## 2. "How Might We" (HMW) Question

> **"How might we warn senior citizens about scam SMS in clear, reassuring words they understand and act on immediately, without causing panic or technical confusion?"**

### Sub-Questions for Ideation:
1. *How might we replace complex technical scores (e.g., "78% probability of spam") with direct, unambiguous behavioral advice (e.g., "STOP: Do not click, call your family")?*
2. *How might we help seniors spot artificial urgency and fear-based extortion before their emotional panic takes over?*
3. *How might we bridge the language and accessibility barrier through large fonts, high-contrast visual cues, and bilingual (English + Malayalam) guidance?*

---

## 3. The 3 Scam Clues Users Missed Most Often

Based on our empirical interview evidence and message analysis from real family phones, senior citizens consistently overlooked these 3 primary indicators:

### 1. Obfuscated & Spoofed Web Links (`[LINK]`, `.apk`, Unofficial Domains)
- **What Scammers Sent:** Links disguised as official portals (`bit.ly/sbi-kyc-verify`, `sbi-yono-update.apk`, `kseb-billpay.in`).
- **Why Seniors Missed It:** Seniors have not been trained to examine domain name structures (e.g., verifying whether `.gov.in` or `onlinesbi.sbi` is the real host). When the SMS body reads *"Dear SBI Customer"*, they assume clicking the blue underlined text is the official procedure recommended by the bank. They cannot differentiate between an official HTTPS web portal and a direct download link for malicious `.apk` spyware.

### 2. Artificial Deadlines & Manufactured Urgency ("Tonight at 9:30 PM", "Within 24 Hours")
- **What Scammers Sent:** Extreme time limits: *"Your power connection will be disconnected tonight at 9:30 PM"*, *"Account blocked within 24 hours"*, or *"SIM card will be deactivated by 8:00 PM"*.
- **Why Seniors Missed It:** Urgency triggers an acute fight-or-flight stress response. In our interviews, both George (65) and Ramanathan (68) panicked because missing the deadline implied real-world disruption (no power at night, unable to purchase medication). The cognitive load of the deadline blinds seniors to obvious red flags, such as why an electricity board would disconnect power on a Sunday night or why a bank would block accounts without registered post.

### 3. Personal Mobile Numbers & Unsolicited Financial Lures / Processing Fees
- **What Scammers Sent:** Personal 10-digit phone numbers (`+91-98xxxxxx`) disguised as "Electricity Executive" or "Bank KYC Officer", and advance fee demands (*"Pay Rs 2,500 fee to release Rs 50,000 lottery"* or *"Pay Rs 10 reconciliation fee via UPI"*).
- **Why Seniors Missed It:** Official organizations send SMS through alphanumeric sender headers (e.g., `AD-SBIINB`, `VM-KSEB`), but seniors do not look at the SMS header. Furthermore, seniors often do not realize that genuine lotteries and government schemes never demand an upfront processing fee to release funds. The lure of prizes or the fear of a small pending fee (Rs 10–Rs 49) feels harmless enough to risk clicking or calling.
