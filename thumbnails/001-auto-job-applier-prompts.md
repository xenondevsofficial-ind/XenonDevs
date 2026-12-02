# Thumbnail Prompts: Video #001 - Auto Job Applier

**Video Title:** "I Automated My Entire Job Application Process (Python + AI)"
**Channel:** XenonDevs
**Style:** High-contrast, face + result + minimal text, consistent brand

---

## 🎨 Brand Visual System

**Colors:**
- Primary Blue: `#00D4FF` (Xenon glow)
- Accent Gold: `#FFD700` (Value/results)
- Dark BG: `#0A0F1A` (Deep space)
- Text White: `#FFFFFF`
- Alert Red: `#FF3366` (For "STOP" / "WARNING" variants)

**Font:** Space Grotesk Bold (headlines), JetBrains Mono (code snippets)

**Layout Template:**
- Safe zone: Top 60% for face + main text
- Bottom 15%: YouTube UI (duration, title) - KEEP CLEAR
- Right 20%: Suggested videos - KEEP CLEAR

---

## 📸 5 Thumbnail Variants

### Variant 1: FACE + RESULT (Main - Highest CTR Expected)

**Concept:** You (shocked/excited) + Terminal showing "147 Applied" + "12 Interviews"

**DALL-E 3 Prompt:**
```
YouTube thumbnail, 1280x720. Young developer (19yo, casual hoodie, messy hair) sitting at desk with dual monitors, face turned to camera with EXTREME shocked/excited expression - wide eyes, open mouth, pointing at left monitor. Left monitor shows dark terminal with bright cyan text: "147 APPLIED" and "12 INTERVIEWS" in large glowing font. Right monitor shows LinkedIn job page. Background: dark room with RGB keyboard glow, code posters. Color palette: #00D4FF (cyan glow on screens), #FFD700 (gold accent on "12 INTERVIEWS"), #0A0F1A (deep dark background). High contrast, sharp focus, cinematic lighting, 8k quality. Text overlay area top-center clear for "147 APPS, 0 COVER LETTERS".
```

**Text Overlay (add in Canva/Photoshop):**
- Top: `147 APPS, 0 COVER LETTERS` (Space Grotesk Bold, #FFD700, stroke #0A0F1A)
- Bottom-left small: `XenonDevs` (brand mark)

---

### Variant 2: BEFORE / AFTER SPLIT (High Curiosity)

**Concept:** Split screen - Left: "Manual: 3hrs/app" (tired you), Right: "Auto: 47sec/app" (chill you + terminal)

**DALL-E 3 Prompt:**
```
YouTube thumbnail, 1280x720. Split vertical down middle. LEFT SIDE: "BEFORE" - tired developer at messy desk, 2am, dark circles, coffee cups everywhere, laptop showing LinkedIn Easy Apply form with "Step 5 of 7", red X marks, clock shows "3:00 AM". Text "3 HRS / APP" in red. RIGHT SIDE: "AFTER" - same developer relaxed, feet up, mechanical keyboard, terminal on screen showing green checkmarks "✅ Applied: Stripe", "✅ Applied: Vercel", clock shows "10:00 AM". Text "47 SEC / APP" in glowing cyan (#00D4FF). Center divider: glowing line #00D4FF. Background dark #0A0F1A. High contrast, dramatic lighting difference between sides.
```

**Text Overlay:**
- Left: `3 HRS / APP` (Red #FF3366, bold)
- Right: `47 SEC / APP` (Cyan #00D4FF, bold)
- Center vertical: `VS` (Small, white)
- Top: `JOB APPLYING` (Small, white)

---

### Variant 3: CODE + RESULT (Dev Audience - Technical Authority)

**Concept:** Close-up terminal/code + "Playwright + Claude API" badges + result number

**DALL-E 3 Prompt:**
```
YouTube thumbnail, 1280x720. Extreme close-up of dark terminal window (VS Code style) filling 80% of frame. Code visible: Python with Playwright + Anthropic imports, class AutoJobApplier, async def run(). Syntax highlighting: cyan (#00D4FF) for keywords, gold (#FFD700) for strings, green for comments. Floating semi-transparent badges overlay: "PLAYWRIGHT" (green badge), "CLAUDE 3.5 SONNET" (purple badge), "PYTHON" (blue badge). Bottom of terminal output shows: "✅ Applied: 147 jobs" "📊 12 Interviews" "💰 $2.40 API cost". Reflection of developer face in monitor glass (subtle). Background pure #0A0F1A. Sharp, crisp, developer aesthetic.
```

**Text Overlay:**
- Top-left: `PYTHON + AI` (Small, #00D4FF)
- Bottom: `147 APPS • 12 INTERVIEWS • $2.40` (JetBrains Mono, #FFD700)

---

### Variant 4: QUESTION / CURIOSITY GAP (Clickbait-y but Honest)

**Concept:** You holding resume + "STOP WRITING COVER LETTERS" + AI brain graphic

**DALL-E 3 Prompt:**
```
YouTube thumbnail, 1280x720. Developer (19yo) center frame, holding physical resume paper with confused/skeptical expression, looking at it then at camera. Behind them, holographic AI brain floating (cyan #00D4FF neural network visualization) with particles flowing from brain to laptop screen showing "COVER LETTER GENERATED ✓". Resume paper has red X mark over "Cover Letter" section. Bold text arc over head: "STOP WRITING COVER LETTERS" in gold (#FFD700) with glow. Subtle circuit board pattern on dark background #0A0F1A. Cinematic rim lighting cyan/gold. 8k, sharp.
```

**Text Overlay:**
- Top arc: `STOP WRITING COVER LETTERS` (Gold #FFD700, Space Grotesk Bold, glow)
- Bottom: `LET AI DO IT` (Cyan #00D4FF, smaller)

---

### Variant 5: SHORTS / VERTICAL (9:16 - For YouTube Shorts/TikTok/Reels)

**Concept:** Vertical - Phone recording terminal + quick cuts

**DALL-E 3 Prompt:**
```
Vertical 9:16 thumbnail (1080x1920). Phone screen recording style. Top 1/3: Developer face (shocked) in circle overlay. Middle: Terminal running - "Applying to Stripe..." "Cover letter generated" "✅ SUBMITTED" in rapid sequence (motion blur effect). Bottom: Stats cards floating: "147 APPLICATIONS" "12 INTERVIEWS" "47 SEC EACH". Background: Dark gradient #0A0F1A to #1a1a2e. Neon cyan (#00D4FF) and gold (#FFD700) accents. TikTok/Reels UI placeholders at bottom (like, comment, share icons faint). High energy, fast-paced feel.
```

**Text Overlay (Safe zones for platform UI):**
- Top (above face): `147 JOBS IN 1 NIGHT` (Bold, gold)
- Middle-right: `47 SEC/APP` (Cyan, badge style)
- Bottom (above UI): `FULL CODE IN BIO` (White, arrow down)

---

## 🛠️ Production Workflow

### Step 1: Generate Base Images
```bash
# Use DALL-E 3 via ChatGPT or API
# Generate all 5 variants
# Save as: thumb_001_v1_main.png, thumb_001_v2_split.png, etc.
```

### Step 2: Add Text in Canva/Photoshop
**Canva Template (create once, reuse):**
- File → Custom dimensions: 1280x720
- Upload base image
- Add text layers (pre-styled)
- Brand kit: Space Grotesk, #00D4FF, #FFD700, #0A0F1A
- Export PNG (not JPG - sharper text)

### Step 3: A/B Test (First 24-48 hours)
```
Upload v1 as main thumbnail
After 2 hours: Check CTR in YouTube Studio
If < 4%: Switch to v2
If < 4%: Switch to v3
Track in analytics spreadsheet
```

### Step 4: Finalize + Repurpose
- Winner → Use for all promos (Twitter, LinkedIn, Discord)
- Create 9:16 version for Shorts
- Create 1:1 for Instagram post

---

## 📊 CTR Benchmarks (Tech Niche)

| CTR Range | Verdict |
|-----------|---------|
| < 2% | Thumbnail failing - change immediately |
| 2-4% | Below average - test variants |
| 4-7% | Good - optimize title instead |
| 7-10% | Excellent - analyze what worked |
| > 10% | Viral potential - double down |

**Target for XenonDevs: 5%+ CTR**

---

## 🎯 Thumbnail Checklist (Per Video)

- [ ] 5 variants generated
- [ ] Text added in brand style
- [ ] Safe zones checked (no text in bottom 15%, right 20%)
- [ ] Exported PNG 1280x720 + 1080x1920
- [ ] v1 uploaded as main
- [ ] CTR monitored at 2hr, 24hr, 48hr
- [ ] Winner documented for future reference
- [ ] Assets saved in `/thumbnails/001-auto-job-applier/`

---

## 📁 File Naming Convention

```
thumbnails/
└── 001-auto-job-applier/
    ├── base_v1_face_result.png      # Raw DALL-E output
    ├── base_v2_before_after.png
    ├── base_v3_code_closeup.png
    ├── base_v4_curiosity.png
    ├── base_v5_shorts_vertical.png
    ├── final_v1_main.png            # With text, ready to upload
    ├── final_v2_split.png
    ├── final_v3_code.png
    ├── final_v4_question.png
    ├── final_v5_shorts.png
    ├── canva_template.json          # Canva brand kit export
    └── ctr_log.csv                  # Date,Variant,Impressions,CTR,Action
```

---

## 💡 Pro Tips for XenonDevs Thumbnails

1. **Consistent face** - Use same 3-4 expressions across videos (shocked, thinking, confident, coding)
2. **Color code series** - AI Automation = Cyan/Blue, Python Scripts = Green, n8n = Purple, Micro-SaaS = Orange
3. **Numbers sell** - Always include specific metrics (147, 47sec, $2.40, 12)
4. **Code aesthetic** - Terminal/code closeups signal "technical, not clickbait"
5. **Test radically different** - Don't just move text; change concept entirely

---

*Generated for XenonDevs Video #001*
*Next: Create Canva brand kit from these specs*