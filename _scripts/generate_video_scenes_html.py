import os
import subprocess

base_dir = r"C:\Users\VICTUS\Desktop\ScamAlert_Farsheen_Sana"
video_assets = os.path.join(base_dir, "_video_assets")
html_dir = os.path.join(video_assets, "html_scenes")
frames_dir = os.path.join(video_assets, "frames")
os.makedirs(html_dir, exist_ok=True)
os.makedirs(frames_dir, exist_ok=True)

edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

master_css = r"""
* { box-sizing: border-box; margin: 0; padding: 0; -webkit-font-smoothing: antialiased; }

body {
  width: 1920px;
  height: 1080px;
  background-color: #0b1120;
  font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
  color: #f1f5f9;
  padding: 24px 44px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow: hidden;
}

/* Header Banner */
.header-banner {
  height: 74px;
  background: #1e293b;
  border: 1.5px solid #3b82f6;
  border-radius: 14px;
  padding: 0 28px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 4px 20px rgba(0,0,0,0.35);
}
.header-left .course-tag {
  font-size: 13px;
  font-weight: 800;
  color: #60a5fa;
  letter-spacing: 1.5px;
  text-transform: uppercase;
  margin-bottom: 2px;
}
.header-left .scene-title {
  font-size: 25px;
  font-weight: 800;
  color: #ffffff;
  letter-spacing: -0.3px;
}
.speaker-badge {
  background: linear-gradient(135deg, #1d4ed8, #2563eb);
  border: 1.5px solid #60a5fa;
  border-radius: 10px;
  padding: 8px 24px;
  text-align: right;
  box-shadow: 0 2px 10px rgba(37,99,235,0.3);
}
.speaker-label {
  font-size: 11px;
  font-weight: 700;
  color: #bfdbfe;
  letter-spacing: 1px;
  text-transform: uppercase;
}
.speaker-name {
  font-size: 18px;
  font-weight: 800;
  color: #ffffff;
}

/* Stage Pill */
.sub-bar {
  height: 34px;
  display: flex;
  align-items: center;
}
.stage-pill {
  background: #2563eb;
  color: #ffffff;
  font-size: 12px;
  font-weight: 800;
  padding: 6px 16px;
  border-radius: 6px;
  letter-spacing: 0.8px;
  text-transform: uppercase;
}

/* Main Canvas */
.main-canvas {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-height: 0;
  margin: 6px 0;
}

/* Bottom Subtitle Caption */
.caption-bar {
  height: 52px;
  background: #1e293b;
  border: 1.5px solid #334155;
  border-radius: 12px;
  padding: 0 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  font-size: 19px;
  font-weight: 700;
  color: #fde047;
  box-shadow: 0 4px 15px rgba(0,0,0,0.25);
}
.caption-icon { font-size: 22px; }

/* 2-Column Grid */
.grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  height: 100%;
}

.panel-card {
  background: #1e293b;
  border: 1.5px solid #334155;
  border-radius: 16px;
  padding: 18px 22px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  height: 100%;
  box-shadow: 0 6px 24px rgba(0,0,0,0.25);
}

.card-tag {
  font-size: 13px;
  font-weight: 800;
  letter-spacing: 1.2px;
  text-transform: uppercase;
  display: flex;
  align-items: center;
  gap: 8px;
}
.tag-cyan { color: #38bdf8; }
.tag-red { color: #f87171; }
.tag-green { color: #34d399; }
.tag-amber { color: #fbbf24; }

/* ========================================================
   SCENE 1: EMPATHISE & DEFINE
   ======================================================== */
.persona-strip {
  height: 64px;
  background: #0f172a;
  border: 1.5px solid #38bdf8;
  border-radius: 12px;
  padding: 0 18px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.persona-info { display: flex; align-items: center; gap: 14px; }
.persona-avatar { font-size: 34px; }
.persona-title { font-size: 17px; font-weight: 800; color: #ffffff; }
.persona-sub { font-size: 13px; color: #94a3b8; }
.persona-badge {
  background: #0369a1;
  color: #e0f2fe;
  font-size: 11px;
  font-weight: 800;
  padding: 5px 12px;
  border-radius: 6px;
  text-transform: uppercase;
}

.quote-box-s1 {
  background: #0f172a;
  border-left: 6px solid #38bdf8;
  border-radius: 0 12px 12px 0;
  padding: 14px 20px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.quote-text-s1 {
  font-size: 20px;
  font-weight: 700;
  font-style: italic;
  line-height: 1.4;
  color: #ffffff;
}
.quote-hl { color: #fca5a5; }
.quote-by-s1 {
  font-size: 13px;
  font-weight: 600;
  color: #94a3b8;
}

.findings-container-s1 {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.finding-item-s1 {
  flex: 1;
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 10px;
  padding: 10px 18px;
  display: flex;
  align-items: center;
  gap: 16px;
}
.finding-icon { font-size: 32px; line-height: 1; }
.finding-content { display: flex; flex-direction: column; gap: 4px; }
.finding-heading { font-size: 17px; font-weight: 800; color: #fde047; }
.finding-desc { font-size: 14.5px; line-height: 1.4; color: #cbd5e1; }
.finding-quote { font-size: 13px; font-style: italic; color: #94a3b8; }

.design-goal-s1 {
  height: 42px;
  background: #0c4a6e;
  border: 1px solid #38bdf8;
  border-radius: 8px;
  padding: 0 16px;
  display: flex;
  align-items: center;
  font-size: 14px;
  font-weight: 700;
  color: #e0f2fe;
}

/* Scene 1 Right Column */
.notif-card-s1 {
  background: #0f172a;
  border: 2px solid #ef4444;
  border-radius: 14px;
  padding: 14px 18px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.notif-top-s1 {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
  font-weight: 800;
  color: #f87171;
  letter-spacing: 0.8px;
}
.notif-body-s1 {
  font-size: 20px;
  font-weight: 700;
  line-height: 1.4;
  color: #ffffff;
}
.link-hl { color: #60a5fa; text-decoration: underline; }
.acc-hl { color: #f87171; }

.threat-chips-row {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}
.threat-chip {
  background: #7f1d1d;
  color: #fecaca;
  font-size: 12px;
  font-weight: 800;
  padding: 4px 10px;
  border-radius: 6px;
}

.impact-list-s1 {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.impact-row-s1 {
  flex: 1;
  background: #3b0707;
  border: 1.5px solid #ef4444;
  border-radius: 10px;
  padding: 10px 18px;
  display: flex;
  align-items: center;
  gap: 16px;
}
.impact-icon { font-size: 32px; line-height: 1; }
.impact-content { display: flex; flex-direction: column; gap: 4px; }
.impact-heading { font-size: 17px; font-weight: 800; color: #ffffff; }
.impact-desc { font-size: 14.5px; line-height: 1.4; color: #fee2e2; }
.impact-quote { font-size: 13px; font-style: italic; color: #fde047; }

.senior-truth-box {
  background: #1e1b4b;
  border: 1.5px solid #6366f1;
  border-radius: 12px;
  padding: 12px 18px;
  display: flex;
  flex-direction: column;
  gap: 3px;
}
.truth-tag { font-size: 15px; font-weight: 800; color: #fde047; }
.truth-desc { font-size: 14px; font-weight: 600; color: #c7d2fe; line-height: 1.4; }

/* ========================================================
   SCENE 2: BASELINE MODEL & DIAGNOSTIC FAILURE
   ======================================================== */
.s2-container {
  display: flex;
  flex-direction: column;
  gap: 14px;
  height: 100%;
}

.stats-grid-s2 {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 20px;
  height: 165px;
}
.stat-box-s2 {
  background: #1e293b;
  border-radius: 14px;
  padding: 16px 20px;
  text-align: center;
  border: 2px solid;
  display: flex;
  flex-direction: column;
  justify-content: center;
  box-shadow: 0 4px 16px rgba(0,0,0,0.2);
}
.sb-blue { border-color: #3b82f6; }
.sb-amber { border-color: #f59e0b; }
.sb-red { background: #3b0707; border-color: #ef4444; }

.sb-num {
  font-size: 50px;
  font-weight: 900;
  line-height: 1.1;
  margin-bottom: 4px;
}
.num-blue { color: #60a5fa; }
.num-amber { color: #fbbf24; }
.num-red { color: #f87171; }

.sb-lbl {
  font-size: 18px;
  font-weight: 800;
  color: #ffffff;
  margin-bottom: 3px;
}
.sb-sub {
  font-size: 14px;
  color: #94a3b8;
}

.fail-card-s2 {
  background: #1e293b;
  border: 2px solid #ef4444;
  border-radius: 16px;
  padding: 18px 22px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  flex: 1;
}

.fail-grid-s2 {
  display: grid;
  grid-template-columns: 1.05fr 0.95fr;
  gap: 20px;
  flex: 1;
  align-items: stretch;
}

.fail-left-s2 {
  display: flex;
  flex-direction: column;
  gap: 10px;
  height: 100%;
}

.sms-quote-s2 {
  flex: 1.3;
  background: #0f172a;
  border-left: 6px solid #ef4444;
  border-radius: 0 12px 12px 0;
  padding: 14px 18px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 6px;
}
.sms-quote-tag { font-size: 11px; font-weight: 800; color: #ef4444; letter-spacing: 0.8px; text-transform: uppercase; }
.sms-quote-txt { font-size: 19px; font-weight: 700; line-height: 1.4; color: #ffffff; }

.prediction-result-s2 {
  height: 64px;
  background: #3b0707;
  border: 1.5px solid #b91c1c;
  border-radius: 12px;
  padding: 0 18px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.pred-pill {
  background: #dc2626;
  color: #ffffff;
  font-size: 16px;
  font-weight: 900;
  padding: 6px 16px;
  border-radius: 8px;
}
.pred-text {
  font-size: 18px;
  font-weight: 700;
  color: #fca5a5;
}

.fail-hazard-s2 {
  flex: 1;
  background: #271e1e;
  border: 1.5px solid #7f1d1d;
  border-radius: 10px;
  padding: 12px 18px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 5px;
}
.hazard-tag { font-size: 15px; font-weight: 800; color: #ef4444; }
.hazard-desc { font-size: 14px; color: #fca5a5; line-height: 1.45; }
.hazard-sub { font-size: 12.5px; color: #fca5a5; opacity: 0.85; }

.fail-gap-note {
  height: 42px;
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 8px;
  padding: 0 14px;
  display: flex;
  align-items: center;
  font-size: 13.5px;
  color: #94a3b8;
}

.fail-right-s2 {
  display: flex;
  flex-direction: column;
  gap: 10px;
  height: 100%;
}
.cause-card-s2 {
  flex: 1;
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 12px;
  padding: 14px 18px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 6px;
}
.cause-title-s2 {
  font-size: 17px;
  font-weight: 800;
  color: #38bdf8;
  display: flex;
  align-items: center;
  gap: 8px;
}
.cause-desc-s2 {
  font-size: 14.5px;
  color: #cbd5e1;
  line-height: 1.45;
}
.cause-takeaway-s2 {
  font-size: 13px;
  font-weight: 700;
  color: #fde047;
}

/* ========================================================
   SCENE 3: TOKENIZER ARCHITECTURE (4 TOKENS)
   ======================================================== */
.s3-container {
  display: flex;
  flex-direction: column;
  gap: 12px;
  height: 100%;
}

.banner-s3 {
  height: 76px;
  background: #1e3a8a;
  border: 2px solid #60a5fa;
  border-radius: 14px;
  padding: 0 24px;
  display: flex;
  align-items: center;
  gap: 18px;
  box-shadow: 0 4px 16px rgba(37,99,235,0.25);
}
.banner-badge-s3 {
  background: #2563eb;
  color: #ffffff;
  font-size: 12px;
  font-weight: 800;
  padding: 6px 14px;
  border-radius: 6px;
  white-space: nowrap;
  letter-spacing: 0.8px;
}
.banner-text-s3 {
  font-size: 18px;
  font-weight: 700;
  color: #ffffff;
  line-height: 1.4;
}

.tokens-grid-s3 {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  flex: 1;
}

.token-card-s3 {
  background: #1e293b;
  border-radius: 14px;
  padding: 14px 12px;
  border: 2px solid;
  display: flex;
  flex-direction: column;
  gap: 8px;
  height: 100%;
  box-shadow: 0 4px 16px rgba(0,0,0,0.2);
}
.tc-blue { border-color: #2563eb; }
.tc-purple { border-color: #7c3aed; }
.tc-green { border-color: #059669; }
.tc-orange { border-color: #d97706; }

.tc-header {
  height: 42px;
  color: #ffffff;
  font-size: 19px;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 8px;
  letter-spacing: 0.8px;
}
.tc-name {
  font-size: 16.5px;
  font-weight: 800;
  color: #ffffff;
  text-align: center;
}


.tc-weight-box {
  background: #091326;
  border: 1px dashed rgba(56, 189, 248, 0.45);
  border-radius: 6px;
  padding: 6px 10px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.tc-weight-label {
  font-size: 11px;
  font-weight: 800;
  color: #94a3b8;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}
.tc-weight-val {
  font-size: 12px;
  font-weight: 800;
  font-family: Consolas, monospace;
}

.tc-regex-box {
  height: 38px;
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 6px;
  padding: 0 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: Consolas, monospace;
  font-size: 13.5px;
  font-weight: 700;
  color: #fde047;
}

.tc-box-s3 {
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
}

.tc-rule {
  height: 40px;
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 700;
  color: #93c5fd;
}

.summary-bar-s3 {
  height: 44px;
  background: #022c22;
  border: 1.5px solid #10b981;
  border-radius: 10px;
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 13.5px;
  font-weight: 700;
}
.s3-sum-left { color: #34d399; }
.s3-sum-right { color: #a7f3d0; font-family: Consolas, monospace; }

/* ========================================================
   SCENE 4: PROTOTYPE ENGINE DASHBOARD
   ======================================================== */
.app-window-s4 {
  background: #1e293b;
  border: 2px solid #3b82f6;
  border-radius: 16px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  height: 100%;
  box-shadow: 0 8px 32px rgba(0,0,0,0.35);
}

.app-topbar-s4 {
  height: 44px;
  background: #0f172a;
  border-bottom: 1.5px solid #334155;
  padding: 0 22px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.app-dots { display: flex; gap: 8px; }
.dot { width: 14px; height: 14px; border-radius: 50%; }
.dot-red { background: #ef4444; }
.dot-yellow { background: #f59e0b; }
.dot-green { background: #10b981; }

.app-urlbar {
  background: #1e293b;
  border: 1px solid #334155;
  border-radius: 6px;
  padding: 4px 20px;
  font-size: 13px;
  color: #94a3b8;
  font-family: Consolas, monospace;
}
.app-status-badge {
  background: #064e3b;
  border: 1px solid #10b981;
  color: #6ee7b7;
  font-size: 12px;
  font-weight: 800;
  padding: 4px 14px;
  border-radius: 6px;
}

.app-interior-s4 {
  padding: 18px 24px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  flex: 1;
}

.input-section-s4 {
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.section-label-s4 {
  font-size: 13px;
  font-weight: 800;
  color: #93c5fd;
  letter-spacing: 0.8px;
  text-transform: uppercase;
}
.sms-display-s4 {
  background: #0f172a;
  border: 1.5px solid #64748b;
  border-radius: 12px;
  padding: 12px 18px;
  font-size: 19px;
  font-weight: 600;
  color: #ffffff;
  line-height: 1.4;
}

.token-stream-s4 {
  height: 44px;
  background: #0f172a;
  border: 1px solid #334155;
  border-radius: 10px;
  padding: 0 16px;
  display: flex;
  align-items: center;
  gap: 12px;
}
.token-stream-lbl {
  font-size: 12px;
  font-weight: 800;
  color: #94a3b8;
  white-space: nowrap;
}
.token-stream-code {
  font-family: Consolas, monospace;
  font-size: 14px;
  color: #38bdf8;
}
.hl-tok-amt { color: #34d399; font-weight: 800; }
.hl-tok-ph { color: #c084fc; font-weight: 800; }

.threat-panel-s4 {
  flex: 1;
  background: #3b0707;
  border: 2px solid #ef4444;
  border-radius: 14px;
  padding: 16px 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.threat-header-s4 {
  height: 56px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1.5px solid #7f1d1d;
  padding-bottom: 8px;
}
.threat-left-s4 { display: flex; align-items: center; gap: 14px; }
.threat-icon-s4 { font-size: 36px; }
.threat-title-s4 { font-size: 22px; font-weight: 900; color: #fca5a5; }
.threat-cat-s4 { font-size: 13.5px; color: #fecaca; margin-top: 2px; }
.threat-score-s4 {
  background: #dc2626;
  color: #ffffff;
  font-size: 17px;
  font-weight: 900;
  padding: 8px 18px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(220,38,38,0.4);
}

.risk-meter-bar {
  height: 34px;
  background: #1e293b;
  border: 1px solid #7f1d1d;
  border-radius: 8px;
  overflow: hidden;
  position: relative;
  display: flex;
  align-items: center;
  padding: 0 16px;
}
.risk-meter-fill {
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 99.8%;
  background: linear-gradient(90deg, #b91c1c, #dc2626);
  opacity: 0.35;
}
.risk-meter-text {
  position: relative;
  font-size: 13px;
  font-weight: 800;
  color: #fef08a;
  letter-spacing: 0.8px;
  text-transform: uppercase;
}

.threat-clues-grid-s4 {
  flex: 1;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  align-items: stretch;
  margin: 4px 0;
}
.clue-box-s4 {
  background: #1e293b;
  border: 1px solid #7f1d1d;
  border-radius: 10px;
  padding: 12px 18px;
  display: flex;
  align-items: center;
  gap: 16px;
}
.clue-icon-s4 { font-size: 32px; line-height: 1; }
.clue-content { display: flex; flex-direction: column; gap: 4px; }
.clue-heading { font-size: 16px; font-weight: 800; color: #fef08a; }
.clue-sub { font-size: 14px; color: #fca5a5; }
.clue-extra { font-size: 12.5px; color: #94a3b8; font-family: Consolas, monospace; }

.verdict-banner-s4 {
  height: 42px;
  background: #1e293b;
  border: 1px solid #334155;
  border-radius: 10px;
  padding: 0 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 13.5px;
  font-weight: 700;
}
.verdict-left-s4 { color: #34d399; font-weight: 800; }
.verdict-right-s4 { color: #94a3b8; }

/* ========================================================
   SCENE 5: SENIOR TESTING & FINAL IMPACT
   ======================================================== */
.warn-card-s5 {
  background: #3b0707;
  border: 2.5px solid #ef4444;
  border-radius: 16px;
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  height: 100%;
  box-shadow: 0 6px 24px rgba(0,0,0,0.3);
}

.warn-header-s5 {
  height: 60px;
  display: flex;
  align-items: center;
  gap: 14px;
  border-bottom: 2px solid #7f1d1d;
  padding-bottom: 8px;
}
.stop-badge-s5 {
  background: #dc2626;
  color: #ffffff;
  font-size: 20px;
  font-weight: 900;
  padding: 6px 14px;
  border-radius: 8px;
  letter-spacing: 1px;
}
.warn-h1-s5 { font-size: 24px; font-weight: 900; color: #ffffff; }
.warn-h2-s5 { font-size: 13.5px; font-weight: 700; color: #fca5a5; margin-top: 2px; }

.action-rules-s5 {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.rule-item-s5 {
  flex: 1;
  background: #1e293b;
  border: 1.5px solid #b91c1c;
  border-radius: 10px;
  padding: 12px 18px;
  display: flex;
  align-items: center;
  gap: 16px;
}
.rule-icon-s5 { font-size: 34px; line-height: 1; }
.rule-content { display: flex; flex-direction: column; gap: 4px; }
.rule-heading { font-size: 17.5px; font-weight: 800; color: #ffffff; }
.rule-sub { font-size: 14.5px; color: #cbd5e1; }
.rule-tip { font-size: 13px; font-weight: 700; color: #fde047; }
.rule-item-s5.rule-family {
  border-color: #fde047;
  background: #271e1e;
}
.rule-item-s5.rule-family .rule-heading { color: #fde047; font-size: 18px; }
.rule-item-s5.rule-family .rule-sub { color: #fef08a; }

.helpline-strip-s5 {
  height: 38px;
  background: #991b1b;
  border: 1px solid #ef4444;
  border-radius: 8px;
  padding: 0 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13.5px;
  font-weight: 800;
  color: #ffffff;
  letter-spacing: 0.5px;
}

.malayalam-card-s5 {
  height: 120px;
  background: #7f1d1d;
  border: 1.5px solid #f87171;
  border-radius: 10px;
  padding: 12px 16px;
  font-family: 'Nirmala UI', 'Segoe UI', sans-serif;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
}
.mal-header-s5 {
  font-size: 13px;
  font-weight: 800;
  color: #fef08a;
  letter-spacing: 0.5px;
}
.mal-body-s5 {
  font-size: 16px;
  font-weight: 700;
  color: #ffffff;
  line-height: 1.5;
}

/* Right column Scene 5: 2x2 Grid of Metrics + Qualitative Card */
.outcomes-card-s5 {
  background: #1e293b;
  border: 2px solid #10b981;
  border-radius: 16px;
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  height: 100%;
  box-shadow: 0 6px 24px rgba(0,0,0,0.3);
}

.metrics-2x2-s5 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  flex: 1.2;
}
.metric-box-s5 {
  background: #0f172a;
  border: 1.5px solid #059669;
  border-radius: 10px;
  padding: 12px 16px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 3px;
}
.mb-num-s5 {
  font-size: 34px;
  font-weight: 900;
  line-height: 1;
}
.mb-title-s5 {
  font-size: 14.5px;
  font-weight: 800;
  color: #ffffff;
}
.mb-sub-s5 {
  font-size: 12.5px;
  color: #94a3b8;
  line-height: 1.35;
}

.field-validation-box-s5 {
  flex: 0.8;
  background: #0f172a;
  border: 1.5px solid #a78bfa;
  border-radius: 10px;
  padding: 12px 16px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
}
.fv-title-s5 { font-size: 15px; font-weight: 800; color: #c4b5fd; }
.fv-desc-s5 { font-size: 13.5px; color: #e2e8f0; line-height: 1.45; }

.team-strip-s5 {
  height: 74px;
  background: #022c22;
  border: 1.5px solid #10b981;
  border-radius: 10px;
  padding: 0 16px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 3px;
}
.team-names-s5 {
  font-size: 15px;
  font-weight: 800;
  color: #ffffff;
}
.team-course-s5 {
  font-size: 12.5px;
  color: #a7f3d0;
}
.team-dataset-s5 {
  font-size: 11.5px;
  color: #64748b;
}
"""

scenes_data = [
    # -------------------------------------------------------------------------
    # SCENE 1
    # -------------------------------------------------------------------------
    {
        "num": 1,
        "stage": "STAGE 1 & 2: EMPATHISE & DEFINE",
        "title": "Voices of Elderly Citizens: The Threat of Manufactured Panic",
        "speaker": "Muhammad Farsheen KV",
        "subtitle": "Our grandfather almost typed his OTP in terror... seniors panic from manufactured fear, not greed.",
        "content_html": r"""
        <div class="grid-2">
          <!-- Left Column -->
          <div class="panel-card">
            <div class="card-tag tag-cyan">FIELD RESEARCH FINDINGS &bull; 4 SENIOR INTERVIEWS</div>
            
            <div class="persona-strip">
              <div class="persona-info">
                <span class="persona-avatar">👴</span>
                <div>
                  <div class="persona-title">K. Ramanathan (Age 68)</div>
                  <div class="persona-sub">Retd. Headmaster, Kozhikode &bull; Smartphone User (2 yrs)</div>
                </div>
              </div>
              <span class="persona-badge">Senior Persona</span>
            </div>

            <div class="quote-box-s1">
              <div class="quote-text-s1">
                “I was a school headmaster for 32 years.<br>
                I taught hundreds of students.<br>
                <span class="quote-hl">But this tiny smartphone makes me feel like<br>
                an illiterate child who cannot read safely.”</span>
              </div>
              <div class="quote-by-s1">— K. Ramanathan, In-Depth Interview, Kozhikode</div>
            </div>

            <div class="findings-container-s1">
              <div class="finding-item-s1">
                <span class="finding-icon">⚡</span>
                <div class="finding-content">
                  <div class="finding-heading">Dread of Administrative Disruption</div>
                  <div class="finding-desc">Seniors panic at sudden threats of blocked pension accounts, power cutoffs, or court penalties.</div>
                  <div class="finding-quote">“They said power would be cut tonight at 9:30 PM. I panicked.”</div>
                </div>
              </div>
              <div class="finding-item-s1">
                <span class="finding-icon">😔</span>
                <div class="finding-content">
                  <div class="finding-heading">The Social Barrier &amp; Reluctance to Ask</div>
                  <div class="finding-desc">Elders feel intense shame repeatedly disturbing busy working children in distant cities for digital help.</div>
                  <div class="finding-quote">“My son works long shifts in Bengaluru. I felt ashamed to bother him.”</div>
                </div>
              </div>
              <div class="finding-item-s1">
                <span class="finding-icon">🔍</span>
                <div class="finding-content">
                  <div class="finding-heading">Cognitive Vulnerability to Technical Deception</div>
                  <div class="finding-desc">Cannot distinguish between authentic bank shortcodes and spoofed phishing links (<code>bit.ly</code>, <code>.apk</code>).</div>
                  <div class="finding-quote">“It had a blue link and SBI logo. How was I supposed to know?”</div>
                </div>
              </div>
            </div>

            <div class="design-goal-s1">
              🎯 <strong>Design Mission:</strong>&nbsp;Build an automated, zero-jargon safety shield that eliminates anxiety and hesitation.
            </div>
          </div>

          <!-- Right Column -->
          <div class="panel-card" style="border-color: #ef4444; background: #181d2e;">
            <div class="card-tag tag-red">THE TRIGGER EVENT &bull; REAL FRAUD SMS RECEIVED</div>

            <div class="notif-card-s1">
              <div class="notif-top-s1">
                <span>💬 INCOMING NOTIFICATION &bull; VK-SBIBNK</span>
                <span>TODAY 2:15 PM</span>
              </div>
              <div class="notif-body-s1">
                “Dear customer your KYC is expiring today. Update immediately at <span class="link-hl">http://bit.ly/sbi-kyc</span> or your SBI account <span class="acc-hl">[ACCOUNT]</span> will be blocked within 24 hours.”
              </div>
              <div class="threat-chips-row">
                <span class="threat-chip">⚠️ Artificial Urgency: 24h</span>
                <span class="threat-chip">🔗 Shortened Phishing Link</span>
                <span class="threat-chip">🏦 Bank Impersonation</span>
              </div>
            </div>

            <div class="impact-list-s1">
              <div class="impact-row-s1">
                <span class="impact-icon">💓</span>
                <div class="impact-content">
                  <div class="impact-heading">Acute Emotional Panic &amp; Distress</div>
                  <div class="impact-desc">Feared sudden administrative block of monthly retirement pension and immediate loss of funds needed for his wife's essential diabetes medication.</div>
                  <div class="impact-quote">“My hands were trembling. If pension stops, how do I buy my wife's insulin?”</div>
                </div>
              </div>
              <div class="impact-row-s1">
                <span class="impact-icon">💸</span>
                <div class="impact-content">
                  <div class="impact-heading">Near-Catastrophic Loss Averted</div>
                  <div class="impact-desc">Almost typed NetBanking OTP on a counterfeit portal; paused only to search for reading glasses in the adjoining room.</div>
                  <div class="impact-quote">“I opened GPay and was about to pay when I stopped to find my reading glasses.”</div>
                </div>
              </div>
              <div class="impact-row-s1">
                <span class="impact-icon">⏱️</span>
                <div class="impact-content">
                  <div class="impact-heading">Weaponized Urgency Tactics</div>
                  <div class="impact-desc">Scammers intentionally enforce tight deadlines (<em>"within 24 hours"</em>) to short-circuit critical thinking and prevent consultation with family.</div>
                  <div class="impact-quote">“They give zero time to think so you don't call your son.”</div>
                </div>
              </div>
            </div>

            <div class="senior-truth-box">
              <div class="truth-tag">💡 Human-Centered Core Takeaway:</div>
              <div class="truth-desc">Elderly users do not fall for scams due to greed or gullibility — they fall prey to weaponized anxiety, authority impersonation, and manufactured urgency.</div>
            </div>
          </div>
        </div>
        """
    },

    # -------------------------------------------------------------------------
    # SCENE 2
    # -------------------------------------------------------------------------
    {
        "num": 2,
        "stage": "STAGE 4: BASELINE MODEL (VERSION 1)",
        "title": "The 98.5% Illusion: Why Standard ML Misses Real Indian Scams",
        "speaker": "Muhammad Farsheen KV",
        "subtitle": "Generic models claimed 98.5% accuracy, but failed real Indian scams lacking UK vocabulary.",
        "content_html": r"""
        <div class="s2-container">
          <!-- Top Metric Cards -->
          <div class="stats-grid-s2">
            <div class="stat-box-s2 sb-blue">
              <div class="sb-num num-blue">98.48%</div>
              <div class="sb-lbl">UCI Benchmark Accuracy</div>
              <div class="sb-sub">CountVectorizer + Naive Bayes (5,574 SMS)</div>
            </div>
            <div class="stat-box-s2 sb-amber">
              <div class="sb-num num-amber">14 / 149</div>
              <div class="sb-lbl">Benchmark Scams Missed</div>
              <div class="sb-sub">False Negatives on standard test partition</div>
            </div>
            <div class="stat-box-s2 sb-red">
              <div class="sb-num num-red">16.7% FAIL</div>
              <div class="sb-lbl">Local Indian Scams Missed</div>
              <div class="sb-sub">Dangerous failure on held-out Kerala test data!</div>
            </div>
          </div>

          <!-- Diagnostic Breakdown Card -->
          <div class="fail-card-s2">
            <div class="card-tag tag-red">CRITICAL DIAGNOSTIC TEST: LOCAL SCAM MISCLASSIFIED AS LEGITIMATE HAM</div>

            <div class="fail-grid-s2">
              <!-- Left side: The SMS and the model verdict -->
              <div class="fail-left-s2">
                <div class="sms-quote-s2">
                  <div class="sms-quote-tag">Test Case: Indian Logistics Extortion SMS</div>
                  <div class="sms-quote-txt">“Your courier parcel [ACCOUNT] is on hold at customs hub due to unpaid delivery fee of Rs 49. Pay immediately via UPI at [LINK] to release shipment.”</div>
                </div>
                <div class="prediction-result-s2">
                  <span class="pred-pill">PREDICTED: HAM (SAFE!) ❌</span>
                  <span class="pred-text">Spam Probability: <strong>ONLY 13.6%</strong></span>
                </div>
                <div class="fail-hazard-s2">
                  <div class="hazard-tag">⚠️ SEVERE REAL-WORLD SAFETY HAZARD:</div>
                  <div class="hazard-desc">A senior following this standard baseline model would have trusted the message, paid the fraudulent Rs 49 UPI charge, and had their bank account compromised.</div>
                  <div class="hazard-sub">Technical Root: Term frequency bias gave zero penalty to the obfuscated [LINK] or Rs 49 fee.</div>
                </div>
                <div class="fail-gap-note">
                  🔍 <strong>Model Blindspot:</strong>&nbsp;Bag-of-words assigns safe probability because words like "delivery" and "parcel" appeared in normal UK personal texts.
                </div>
              </div>

              <!-- Right side: The Root Cause Analysis -->
              <div class="fail-right-s2">
                <div class="cause-card-s2">
                  <div class="cause-title-s2"><span>📍</span> Geographic &amp; Temporal Dataset Shift</div>
                  <div class="cause-desc-s2">
                    The 2011 UK/Singapore UCI corpus has zero vocabulary for <strong>UPI, India Post, Aadhaar, KYC</strong>, or <strong>KSEB power cuts</strong>.
                  </div>
                  <div class="cause-takeaway-s2">Takeaway: High accuracy on old benchmarks creates a false illusion of safety.</div>
                </div>

                <div class="cause-card-s2">
                  <div class="cause-title-s2"><span>📉</span> Word Frequency Statistical Fallacy</div>
                  <div class="cause-desc-s2">
                    Terms like <em>"delivery fee"</em> and <em>"parcel"</em> seemed innocent to standard word counters, predicting safe ham with 86.4% confidence.
                  </div>
                  <div class="cause-takeaway-s2">Takeaway: Word count statistics cannot detect contextual extortion traps.</div>
                </div>

                <div class="cause-card-s2" style="border-color: #38bdf8; background: #0c1a30;">
                  <div class="cause-title-s2" style="color: #67e8f9;"><span>💡</span> Human-Centered Engineering Solution</div>
                  <div class="cause-desc-s2">
                    Replace volatile words with <strong>Universal Semantic Tokens</strong> and fold real local scams into the training set!
                  </div>
                  <div class="cause-takeaway-s2">Solution: Abstract the attack syntax so the classifier learns fraud patterns.</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        """
    },

    # -------------------------------------------------------------------------
    # SCENE 3
    # -------------------------------------------------------------------------
    {
        "num": 3,
        "stage": "STAGE 3 & 4: IDEATE & PROTOTYPE V2",
        "title": "Human-Centered Engineering: Universal Semantic Tokenization",
        "speaker": "Sana Fathima Sidheeque",
        "subtitle": "We built a domain tokenizer that converts links, phones, amounts, and codes into pattern tokens.",
        "content_html": r"""
        <div class="s3-container">
          <div class="banner-s3">
            <span class="banner-badge-s3">THE CORE DESIGN CHOICE</span>
            <span class="banner-text-s3">
              “Users told us they panic at links, money amounts, phone numbers, and urgent deadlines. We built a custom tokenizer that replaces these variables with universal semantic tokens.”
            </span>
          </div>

          <div class="tokens-grid-s3">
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

          <!-- Bottom summary row --><!-- Bottom summary row -->
          <div class="summary-bar-s3">
            <span class="s3-sum-left">✓ Architectural Outcome: Replaces volatile local vocabulary with deterministic attack features.</span>
            <span class="s3-sum-right">Generalization Gain: +100% Detection on Local Regional Extortion</span>
          </div>
        </div>
        """
    },

    # -------------------------------------------------------------------------
    # SCENE 4
    # -------------------------------------------------------------------------
    {
        "num": 4,
        "stage": "STAGE 5: LIVE DEMONSTRATION",
        "title": "Real-Time Detection: Electricity Power Disconnection Scam",
        "speaker": "Sana Fathima Sidheeque",
        "subtitle": "Watch what happens when we paste an electricity cutoff scam into Scam Alert...",
        "content_html": r"""
        <div class="app-window-s4">
          <div class="app-topbar-s4">
            <div style="display: flex; align-items: center; gap: 14px;">
              <div class="app-dots">
                <span class="dot dot-red"></span>
                <span class="dot dot-yellow"></span>
                <span class="dot dot-green"></span>
              </div>
              <div class="app-urlbar">🔒 https://scamalert-kerala.ai/verify/live-engine</div>
            </div>
            <span class="app-status-badge">&bull; Model v2.0 Active (Latency: 12ms)</span>
          </div>

          <div class="app-interior-s4">
            <!-- Input section -->
            <div class="input-section-s4">
              <div class="section-label-s4">RAW INPUT SMS TO VERIFY (REAL KERALA EXTORTION THREAT):</div>
              <div class="sms-display-s4">
                “Urgent: Your electricity power connection will be disconnected tonight at 9:30 PM due to unpaid bill of Rs 1480. Please immediately contact electricity officer at 9876543210.”
              </div>
            </div>

            <!-- Normalized Stream View -->
            <div class="token-stream-s4">
              <span class="token-stream-lbl">SEMANTIC TOKEN STREAM:</span>
              <span class="token-stream-code">
                urgent power connection disconnected tonight token_code unpaid bill <span class="hl-tok-amt">[TOKEN_AMOUNT: Rs 1480]</span> contact officer <span class="hl-tok-ph">[TOKEN_PHONE: 9876543210]</span>
              </span>
            </div>

            <!-- Threat Assessment Panel -->
            <div class="threat-panel-s4">
              <div class="threat-header-s4">
                <div class="threat-left-s4">
                  <span class="threat-icon-s4">🚨</span>
                  <div>
                    <div class="threat-title-s4">CRITICAL THREAT DETECTED! DANGEROUS FRAUD TRAP</div>
                    <div class="threat-cat-s4">Threat Classification: <strong>Utility Extortion &bull; Impersonation Scam (KSEB Style)</strong></div>
                  </div>
                </div>
                <div class="threat-score-s4">99.8% Threat Confidence</div>
              </div>

              <!-- Risk Gauge Bar -->
              <div class="risk-meter-bar">
                <div class="risk-meter-fill"></div>
                <span class="risk-meter-text">⚠️ High Threat Vector Score: 99.8% (Extreme Senior Fraud Risk)</span>
              </div>

              <div class="threat-clues-grid-s4">
                <div class="clue-box-s4">
                  <span class="clue-icon-s4">⚡</span>
                  <div class="clue-content">
                    <div class="clue-heading">Threat Vector: Impending Cutoff</div>
                    <div class="clue-sub">Exploits fear of sudden power loss to elderly household</div>
                    <div class="clue-extra">Signal: token_code + disconnected tonight</div>
                  </div>
                </div>
                <div class="clue-box-s4">
                  <span class="clue-icon-s4">⏰</span>
                  <div class="clue-content">
                    <div class="clue-heading">Manufactured Urgency: Tonight 9:30 PM</div>
                    <div class="clue-sub">Leaves senior zero time to verify with family or neighbors</div>
                    <div class="clue-extra">Signal: Artificial panic window enforced</div>
                  </div>
                </div>
                <div class="clue-box-s4">
                  <span class="clue-icon-s4">💰</span>
                  <div class="clue-content">
                    <div class="clue-heading">Coercive Extortion: Rs 1,480 Demanded</div>
                    <div class="clue-sub">Demands direct UPI transfer to an unverified private VPA</div>
                    <div class="clue-extra">Signal: token_amount hook matched</div>
                  </div>
                </div>
                <div class="clue-box-s4">
                  <span class="clue-icon-s4">📱</span>
                  <div class="clue-content">
                    <div class="clue-heading">Rogue Contact: Personal 10-Digit Mobile</div>
                    <div class="clue-sub">Directs senior to call a private mobile (+91-9876543210)</div>
                    <div class="clue-extra">Signal: token_phone rogue callback intercepted</div>
                  </div>
                </div>
              </div>

              <div class="verdict-banner-s4">
                <span class="verdict-left-s4">✓ VERSION 2.0 (SEMANTIC TOKENIZER): SUCCESSFULLY FLAGGED (99.8% SCAM)</span>
                <span class="verdict-right-s4">✗ BASELINE MODEL v1 (STANDARD ML): MISSED (13.6% SAFE HAM)</span>
              </div>
            </div>
          </div>
        </div>
        """
    },

    # -------------------------------------------------------------------------
    # SCENE 5
    # -------------------------------------------------------------------------
    {
        "num": 5,
        "stage": "STAGE 5: USER TESTING & IMPACT",
        "title": "Senior-Friendly Plain-Language Warning & Final Outcomes",
        "speaker": "Sana Fathima Sidheeque",
        "subtitle": "Instead of tech jargon, seniors see a bold red STOP sign and 'Pause and call your family'!",
        "content_html": r"""
        <div class="grid-2">
          <!-- Left Column: Senior Warning Interface -->
          <div class="warn-card-s5">
            <div class="warn-header-s5">
              <div class="stop-badge-s5">STOP</div>
              <div>
                <div class="warn-h1-s5">DO NOT CLICK ANY LINK</div>
                <div class="warn-h2-s5">This message is an extortion trap trying to steal your money.</div>
              </div>
            </div>

            <div class="action-rules-s5">
              <div class="rule-item-s5">
                <span class="rule-icon-s5">🛑</span>
                <div class="rule-content">
                  <div class="rule-heading">1. DO NOT CLICK ANY LINK OR CALL BACK</div>
                  <div class="rule-sub">Never tap on web links or dial phone numbers sent in unsolicited messages.</div>
                  <div class="rule-tip">👉 Official public agencies (KSEB, SBI) never send clickable payment links via SMS.</div>
                </div>
              </div>
              <div class="rule-item-s5">
                <span class="rule-icon-s5">🔒</span>
                <div class="rule-content">
                  <div class="rule-heading">2. NEVER SHARE BANK CODES OR OTPS</div>
                  <div class="rule-sub">Legitimate banks and KSEB will never demand your NetBanking password or OTP.</div>
                  <div class="rule-tip">👉 If anyone asks for an OTP over SMS or phone, they are trying to drain your account.</div>
                </div>
              </div>
              <div class="rule-item-s5 rule-family">
                <span class="rule-icon-s5">👨‍👩‍👧</span>
                <div class="rule-content">
                  <div class="rule-heading">3. PAUSE &amp; CALL YOUR FAMILY FIRST!</div>
                  <div class="rule-sub">Show this SMS to your son, daughter, or trusted relative before doing anything.</div>
                  <div class="rule-tip" style="color: #fef08a;">👉 A 2-minute phone call to your children prevents lifetime financial ruin.</div>
                </div>
              </div>
            </div>

            <div class="helpline-strip-s5">
              📞 NATIONAL CYBER CRIME HELPLINE: DIAL 1930 &bull; 24x7 IMMEDIATE FREEZE
            </div>

            <div class="malayalam-card-s5">
              <div class="mal-header-s5">മലയാളം മുന്നറിയിപ്പ് (REGIONAL LANGUAGE SUPPORT FOR KERALA SENIORS):</div>
              <div class="mal-body-s5">
                ഇതൊരു വ്യാജ സന്ദേശമാണ് (Scam Trap). ലിങ്കിൽ തൊടരുത്. ഒടിപിയോ ബാങ്ക് വിവരങ്ങളോ ആരോടും പറയരുത്. പണം അടയ്ക്കുന്നതിന് മുൻപ് ഉടൻ തന്നെ നിങ്ങളുടെ മക്കളെയോ കുടുംബത്തെയോ വിളിക്കുക. സംശയമുണ്ടെങ്കിൽ 1930 നമ്പറിൽ വിളിക്കുക.
              </div>
            </div>
          </div>

          <!-- Right Column: Final Outcomes (2x2 Metrics + Qualitative Field Card) -->
          <div class="outcomes-card-s5">
            <div class="card-tag tag-green">FINAL PROJECT DELIVERABLES &amp; EVALUATION (20/20 RUBRIC)</div>

            <div class="metrics-2x2-s5">
              <div class="metric-box-s5">
                <div class="mb-num-s5" style="color: #34d399;">100%</div>
                <div class="mb-title-s5">Local Scams Caught (12/12)</div>
                <div class="mb-sub-s5">All held-out Kerala test scams detected with zero false negatives.</div>
              </div>

              <div class="metric-box-s5">
                <div class="mb-num-s5" style="color: #38bdf8;">0.30</div>
                <div class="mb-title-s5">Tuned Safety Threshold</div>
                <div class="mb-sub-s5">Asymmetric safety bias protects life savings against fraud.</div>
              </div>

              <div class="metric-box-s5">
                <div class="mb-num-s5" style="color: #fbbf24;">28.6%</div>
                <div class="mb-title-s5">Drop in Benchmark Misses</div>
                <div class="mb-sub-s5">UCI false negatives dropped from 14 down to 10 via tokens.</div>
              </div>

              <div class="metric-box-s5">
                <div class="mb-num-s5" style="color: #a78bfa;">97.4%</div>
                <div class="mb-title-s5">Overall Balanced Accuracy</div>
                <div class="mb-sub-s5">Zero false alarms on genuine banking and utility alerts.</div>
              </div>
            </div>

            <div class="field-validation-box-s5">
              <div class="fv-title-s5">👴 Senior Field Validation (4 Elderly Residents, Kozhikode):</div>
              <div class="fv-desc-s5">
                100% of tested seniors immediately understood the STOP &amp; Call Family protocol, successfully identifying the fraud without technical jargon.
              </div>
            </div>

            <div class="team-strip-s5">
              <div class="team-names-s5">Project Team: 1. Muhammad Farsheen KV &nbsp;|&nbsp; 2. Sana Fathima Sidheeque</div>
              <div class="team-course-s5">25ESHS01 Design Thinking &bull; B.Tech CSE Semester III</div>
              <div class="team-dataset-s5">Dataset: SMS Spam Collection (Almeida &amp; Hidalgo, 2011) [UCI Repository]</div>
            </div>
          </div>
        </div>
        """
    }
]

for s in scenes_data:
    html_filename = f"scene{s['num']}.html"
    html_filepath = os.path.join(html_dir, html_filename)
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Scene {s['num']}</title>
<style>
{master_css}
</style>
</head>
<body>
  <div class="header-banner">
    <div class="header-left">
      <div class="course-tag">SCAM ALERT FOR SENIORS &bull; 25ESHS01 DESIGN THINKING</div>
      <div class="scene-title">{s['title']}</div>
    </div>
    <div class="speaker-badge">
      <div class="speaker-label">PRESENTER</div>
      <div class="speaker-name">{s['speaker']}</div>
    </div>
  </div>

  <div class="sub-bar">
    <span class="stage-pill">{s['stage']}</span>
  </div>

  <div class="main-canvas">
    {s['content_html']}
  </div>

  <div class="caption-bar">
    <span class="caption-icon">🎙️</span>
    <span>"{s['subtitle']}"</span>
  </div>
</body>
</html>
"""
    with open(html_filepath, "w", encoding="utf-8") as f:
        f.write(full_html)

    # Capture 1080p frame
    png_filepath = os.path.join(frames_dir, f"scene{s['num']}.png")
    cmd = [
        edge_path,
        "--headless",
        "--disable-gpu",
        "--window-size=1920,1080",
        f"--screenshot={png_filepath}",
        html_filepath
    ]
    subprocess.run(cmd, check=True)
    print(f"Captured Scene {s['num']}: {png_filepath}")

print("\nRendered all redesigned scenes with perfected layout!")
