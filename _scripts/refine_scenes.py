# refine_scenes.py - Part 2 for Scene 3 complete layout enrichment
path = r"C:\Users\VICTUS\Desktop\ScamAlert_Farsheen_Sana\_scripts\generate_video_scenes_html.py"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# Let's adjust CSS for Scene 3
old_css_s3 = """.tc-box-s3 {
  flex: 1;
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 8px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 6px;
}
.tc-box-title {
  font-size: 12px;
  font-weight: 800;
  color: #94a3b8;
  text-transform: uppercase;
  letter-spacing: 0.6px;
}
.tc-box-content {
  font-family: Consolas, monospace;
  font-size: 14.5px;
  font-weight: 700;
  color: #38bdf8;
  line-height: 1.5;
}

.tc-desc-box {
  flex: 1.3;
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 8px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 6px;
}
.tc-desc-text {
  font-size: 14.5px;
  color: #cbd5e1;
  line-height: 1.5;
}
.tc-desc-benefit {
  font-size: 13px;
  font-weight: 700;
  color: #6ee7b7;
}"""

new_css_s3 = """.tc-box-s3 {
  flex: 1.1;
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 8px;
  padding: 10px 12px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 6px;
}
.tc-box-title {
  font-size: 11.5px;
  font-weight: 800;
  color: #94a3b8;
  text-transform: uppercase;
  letter-spacing: 0.6px;
}
.tc-box-content {
  font-family: Consolas, monospace;
  font-size: 13.5px;
  font-weight: 700;
  color: #38bdf8;
  line-height: 1.45;
}
.tc-box-sub {
  font-size: 12px;
  color: #cbd5e1;
  line-height: 1.35;
  border-top: 1px solid #1e293b;
  padding-top: 4px;
}

.tc-desc-box {
  flex: 1.4;
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 8px;
  padding: 10px 12px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 6px;
}
.tc-desc-text {
  font-size: 13.5px;
  color: #cbd5e1;
  line-height: 1.45;
}
.tc-desc-insight {
  font-size: 12px;
  color: #fde047;
  line-height: 1.35;
  background: rgba(253, 224, 71, 0.08);
  border-left: 3px solid #eab308;
  padding: 4px 6px;
  border-radius: 4px;
}
.tc-desc-benefit {
  font-size: 12.5px;
  font-weight: 700;
  color: #6ee7b7;
}"""

if old_css_s3 in content:
    content = content.replace(old_css_s3, new_css_s3)
    print("Updated Scene 3 CSS successfully!")
else:
    print("Could not match old_css_s3, skipping CSS replace")

# Now let's replace Scene 3 token cards content
import re
# Find the tokens-grid-s3 container
pattern = r'<div class="tokens-grid-s3">.*?<!-- Bottom summary row -->'
match = re.search(pattern, content, re.DOTALL)
if match:
    replacement_grid = """<div class="tokens-grid-s3">
            <!-- Token 1 -->
            <div class="token-card-s3 tc-blue">
              <div class="tc-header" style="background: #2563eb;">TOKEN_URL</div>
              <div class="tc-name">Web Links &amp; Portals</div>
              <div class="tc-regex-box">(https?://\S+|bit\.ly/\S+|\.apk)</div>
              
              <div class="tc-weight-box">
                <span class="tc-weight-label">Log-Odds Weight:</span>
                <span class="tc-weight-val" style="color: #60a5fa;">+8.42 (High Scam Risk)</span>
              </div>

              <div class="tc-box-s3">
                <div class="tc-box-title">Attack Patterns Intercepted:</div>
                <div class="tc-box-content">
                  &bull; bit.ly/sbi-kyc<br>
                  &bull; sbi-yono.apk<br>
                  &bull; kseb-billpay.in<br>
                  &bull; pan-update.me
                </div>
                <div class="tc-box-sub">Catches obfuscated domains and direct APK malware.</div>
              </div>

              <div class="tc-desc-box">
                <div class="tc-box-title">How It Protects Seniors:</div>
                <div class="tc-desc-text">
                  Normalizes all URLs so the model learns that unverified external links represent extreme extortion risk.
                </div>
                <div class="tc-desc-insight">💡 <strong>DT Insight:</strong> Seniors cannot read tiny 10pt URLs on mobile screens.</div>
                <div class="tc-desc-benefit">🛡️ Elderly Defense: Defeats spoofed bank portal traps.</div>
              </div>

              <div class="tc-rule">🛡️ Defense: Link Generalization</div>
            </div>

            <!-- Token 2 -->
            <div class="token-card-s3 tc-purple">
              <div class="tc-header" style="background: #7c3aed;">TOKEN_PHONE</div>
              <div class="tc-name">Callback Phone Numbers</div>
              <div class="tc-regex-box">(\+91[\-\s]?)?[6-9]\d{9}</div>

              <div class="tc-weight-box">
                <span class="tc-weight-label">Log-Odds Weight:</span>
                <span class="tc-weight-val" style="color: #c084fc;">+6.85 (Callback Trap)</span>
              </div>
              
              <div class="tc-box-s3">
                <div class="tc-box-title">Attack Patterns Intercepted:</div>
                <div class="tc-box-content">
                  &bull; +91-9876543210<br>
                  &bull; 9447123456<br>
                  &bull; 080-69234101<br>
                  &bull; 10-Digit Rogue Mobiles
                </div>
                <div class="tc-box-sub">Catches unofficial mobiles posing as bank helplines.</div>
              </div>

              <div class="tc-desc-box">
                <div class="tc-box-title">How It Protects Seniors:</div>
                <div class="tc-desc-text">
                  Flags personal mobile numbers masquerading as official electricity board or banking staff.
                </div>
                <div class="tc-desc-insight">💡 <strong>DT Insight:</strong> In panic, seniors dial back immediately and get defrauded.</div>
                <div class="tc-desc-benefit">🛡️ Elderly Defense: Blocks fake officer callback traps.</div>
              </div>

              <div class="tc-rule">🛡️ Defense: Mobile Interception</div>
            </div>

            <!-- Token 3 -->
            <div class="token-card-s3 tc-green">
              <div class="tc-header" style="background: #059669;">TOKEN_AMOUNT</div>
              <div class="tc-name">Financial Demands &amp; Lures</div>
              <div class="tc-regex-box">(Rs\.?\s*\d+|₹\s*\d+)</div>

              <div class="tc-weight-box">
                <span class="tc-weight-label">Log-Odds Weight:</span>
                <span class="tc-weight-val" style="color: #34d399;">+5.18 (Extortion Hook)</span>
              </div>
              
              <div class="tc-box-s3">
                <div class="tc-box-title">Attack Patterns Intercepted:</div>
                <div class="tc-box-content">
                  &bull; Rs 49 Delivery Fee<br>
                  &bull; Rs 1480 Power Bill<br>
                  &bull; ₹50,000 Lottery Lure<br>
                  &bull; Rs 10,000 Fine Penalty
                </div>
                <div class="tc-box-sub">Catches coercive micro-charges &amp; deceptive jackpots.</div>
              </div>

              <div class="tc-desc-box">
                <div class="tc-box-title">How It Protects Seniors:</div>
                <div class="tc-desc-text">
                  Detects financial extortion hooks, whether low-stake coercive fees or grand prize promises.
                </div>
                <div class="tc-desc-insight">💡 <strong>DT Insight:</strong> Tiny ₹49 fee seems harmless, lowering senior defenses.</div>
                <div class="tc-desc-benefit">🛡️ Elderly Defense: Exposes coercive fee traps.</div>
              </div>

              <div class="tc-rule">🛡️ Defense: Extortion Hook</div>
            </div>

            <!-- Token 4 -->
            <div class="token-card-s3 tc-orange">
              <div class="tc-header" style="background: #d97706;">TOKEN_CODE</div>
              <div class="tc-name">Credentials &amp; References</div>
              <div class="tc-regex-box">(A/C\s*\d+|OTP\s*:?\s*\d+)</div>

              <div class="tc-weight-box">
                <span class="tc-weight-label">Log-Odds Weight:</span>
                <span class="tc-weight-val" style="color: #fbbf24;">+7.34 (Credential Theft)</span>
              </div>
              
              <div class="tc-box-s3">
                <div class="tc-box-title">Attack Patterns Intercepted:</div>
                <div class="tc-box-content">
                  &bull; A/C 45892301<br>
                  &bull; OTP: 789123<br>
                  &bull; Ref #TXN9821<br>
                  &bull; PIN / CVV Requests
                </div>
                <div class="tc-box-sub">Catches credential harvesting &amp; spoofed account IDs.</div>
              </div>

              <div class="tc-desc-box">
                <div class="tc-box-title">How It Protects Seniors:</div>
                <div class="tc-desc-text">
                  Identifies unauthorized attempts to solicit authentication codes and sensitive pension IDs.
                </div>
                <div class="tc-desc-insight">💡 <strong>DT Insight:</strong> Seniors mistake OTP prompts for official verification.</div>
                <div class="tc-desc-benefit">🛡️ Elderly Defense: Shields retirement pension funds.</div>
              </div>

              <div class="tc-rule">🛡️ Defense: Credential Shield</div>
            </div>
          </div>

          <!-- Bottom summary row -->"""
    content = content[:match.start()] + replacement_grid + content[match.end() - len('<!-- Bottom summary row -->'):]
    print("Replaced Scene 3 grid successfully!")
else:
    print("Could not find pattern for tokens-grid-s3")

with open(path, "w", encoding="utf-8") as f:
    f.write(content)
print("Updated generate_video_scenes_html.py successfully!")
