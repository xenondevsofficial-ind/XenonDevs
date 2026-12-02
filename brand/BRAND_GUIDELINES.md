# XenonDevs Brand Guidelines

## 🎨 Visual Identity

### Logo
**Concept:** Xenon atom (noble gas #54) - nucleus + electron orbitals forming "X" and ">" (play/forward)
**Variants:**
- Primary: Full logo + wordmark
- Icon only: Atom symbol (for favicon, app icon, watermark)
- Horizontal: Icon + "XenonDevs" (for banners)
- Mono: Single color versions

### Color Palette

| Role | Hex | RGB | Usage |
|------|-----|-----|-------|
| **Primary - Xenon Blue** | `#00D4FF` | 0, 212, 255 | CTAs, links, highlights, glow effects |
| **Accent - Gold** | `#FFD700` | 255, 215, 0 | Numbers, results, premium badges |
| **Dark - Deep Space** | `#0A0F1A` | 10, 15, 26 | Backgrounds, code blocks, text primary |
| **Dark Elevated** | `#131B2E` | 19, 27, 46 | Cards, modals, elevated surfaces |
| **Mid - Slate** | `#3A4A6B` | 58, 74, 107 | Borders, dividers, secondary text |
| **Light - Nebula** | `#F0F4FA` | 240, 244, 250 | Light mode backgrounds |
| **Text Primary** | `#E8ECF4` | 232, 236, 244 | Headings, body (dark mode) |
| **Text Secondary** | `#8B9DC3` | 139, 157, 195 | Captions, metadata |
| **Success - Terminal Green** | `#00FF88` | 0, 255, 136 | Success states, green checkmarks |
| **Error - Alert Red** | `#FF3366` | 255, 51, 102 | Errors, warnings, "STOP" text |
| **Purple - AI** | `#A855F7` | 168, 85, 247 | AI features, Claude badges |
| **Orange - n8n/Automation** | `#F97316` | 249, 115, 22 | Workflow, automation badges |

**Gradients:**
- Primary: `linear-gradient(135deg, #00D4FF 0%, #A855F7 100%)`
- Gold: `linear-gradient(135deg, #FFD700 0%, #F97316 100%)`
- Dark: `linear-gradient(180deg, #0A0F1A 0%, #131B2E 100%)`

### Typography

| Role | Font | Fallback | Weights |
|------|------|----------|---------|
| **Display/Headlines** | `Space Grotesk` | `system-ui, sans-serif` | 400, 500, 600, 700 |
| **Body/UI** | `Inter` | `system-ui, sans-serif` | 400, 500, 600 |
| **Code/Terminal** | `JetBrains Mono` | `Fira Code, monospace` | 400, 500, 600 |
| **Numbers/Data** | `JetBrains Mono` | `SF Mono, monospace` | 500, 600, 700 |

**Scale:**
- Display XL: 48px / 1.1 (hero titles)
- Display LG: 36px / 1.2 (section headers)
- Display MD: 28px / 1.3 (card titles)
- Display SM: 22px / 1.4 (subsection)
- Body LG: 18px / 1.6 (lead paragraphs)
- Body MD: 16px / 1.6 (default)
- Body SM: 14px / 1.5 (captions)
- Code: 14px / 1.6 (monospace)

### Spacing System
Base unit: 4px
- xs: 4px
- sm: 8px
- md: 16px
- lg: 24px
- xl: 32px
- 2xl: 48px
- 3xl: 64px

### Border Radius
- Sharp: 0px (code blocks, terminals)
- Small: 4px (buttons, badges)
- Medium: 8px (cards, inputs)
- Large: 16px (modals, sheets)
- Full: 9999px (pills, avatars)

### Shadows
- Subtle: `0 1px 2px rgba(0,0,0,0.3)`
- Card: `0 4px 12px rgba(0,0,0,0.4)`
- Elevated: `0 8px 32px rgba(0,0,0,0.5)`
- Glow (Primary): `0 0 24px rgba(0, 212, 255, 0.3)`
- Glow (Gold): `0 0 24px rgba(255, 215, 0, 0.3)`

---

## 📱 Platform Specifications

### YouTube
**Channel Banner:** 2560 x 1440 (safe area 1546 x 423)
- Left: Logo + "Automate the boring. Ship the valuable."
- Center: "New videos Tue/Thu • Python • AI • Automation"
- Right: Social icons + "XenonDevs"

**Profile Picture:** 800 x 800 (circular crop)
- Atom icon only, centered, cyan glow on dark

**Video Thumbnail:** 1280 x 720 (16:9)
- See thumbnail guidelines in `/thumbnails/`

**Watermark:** 150 x 150 (transparent PNG)
- Atom icon, 50% opacity, bottom-right

### Twitter/X
**Header:** 1500 x 500
**Profile:** 400 x 400
**In-stream:** 1600 x 900 (16:9)

### LinkedIn
**Banner:** 1584 x 396
**Profile:** 400 x 400

### Instagram/TikTok/Reels
**Profile:** 320 x 320
**Post:** 1080 x 1080 (1:1)
**Story/Reel:** 1080 x 1920 (9:16)
**Thumbnail:** 1080 x 1920 (9:16)

### GitHub
**Profile:** 400 x 400
**Repo Social Preview:** 1280 x 640

### Discord
**Server Icon:** 512 x 512
**Banner:** 960 x 540 (16:9)

---

## 🎬 Video Brand Elements

### Intro (5 seconds)
- Black screen → Xenon atom animation (electrons orbit → form "X" → expand to logo)
- Sound: Subtle synth "power up" + "XenonDevs" whisper
- Cut to: You at desk, terminal visible

### Outro (8 seconds)
- "Automate the boring. Ship the valuable." (text animation)
- Subscribe button animation (bell rings)
- Next video recommendation (auto-populated)
- Social handles + GitHub link
- Fade to black with atom pulse

### Lower Thirds
**Name:** "XenonDevs" (Space Grotesk 600, 24px, #00D4FF)
**Title:** "AI Automation for Devs" (Inter 400, 16px, #8B9DC3)
**Background:** Dark elevated card, 8px radius, subtle glow

### Code Display Style
- Editor: VS Code (One Dark Pro theme modified)
- Font: JetBrains Mono 14px, ligatures on
- Highlight: Current line #1E2A3A
- Selection: #00D4FF33
- Line numbers: On
- Minimap: Off

### Terminal Style
- Background: #0A0F1A
- Prompt: `xenon@dev:~$ ` (cyan)
- Command: White
- Output: #8B9DC3
- Success: #00FF88
- Error: #FF3366

---

## 🎙️ Voice & Tone

### Personality
- **Competent but accessible** - Senior dev teaching juniors
- **No fluff** - Respect viewer's time
- **Show, don't tell** - Code > opinions
- **Honest** - Show failures, costs, tradeoffs
- **Builder mindset** - "Here's what I built, here's the code"

### Vocabulary
**Use:** Script, automate, pipeline, deploy, ship, refactor, optimize, latency, throughput, boilerplate, scaffold, orchestrate
**Avoid:** "Guys," "Hey everyone," "In this video," "Without further ado," "Game changer," "Revolutionary," "Insane," "Crazy"

### Sentence Structure
- Short. Active. Imperative.
- "Run this." not "You can run this."
- "The script scrapes jobs." not "What the script does is it scrapes jobs."

### Humor
- Dry, self-deprecating, dev-relatable
- "It works on my machine" (then show CI passing)
- "Commit message: 'fix stuff'"
- "Me: writes 500 lines. Also me: 'delete node_modules'"

---

## 📝 Content Templates

### Video Title Formula
```
[Result] + [Method] + [Tool/Stack]
"I Automated X with Y (Z)"
"Build a $X/mo SaaS in Y Hours (Z Stack)"
"X vs Y vs Z: Real Benchmarks"
"How to X Without Y (Z Script Included)"
```

### Description Template
```
[One-sentence hook with result]

🔗 GitHub: [link]
📝 Blog/Article: [link]
🐦 Twitter: @XenonDevs
💬 Discord: [link]
📧 Newsletter: [link]

TIMESTAMPS:
0:00 - [Hook]
X:XX - [Section]
...

TAGS: #Python #Automation #AI #XenonDevs
```

### GitHub Repo Structure (Per Tutorial)
```
tutorials/XXX-name/
├── main.py              # Complete working code
├── requirements.txt     # Dependencies
├── .env.example         # Config template
├── README.md            # Tutorial documentation
├── assets/              # Images, diagrams
└── tests/               # Optional: test files
```

---

## 🛠️ Design Tools & Assets

### Design Files (Create in Figma)
- [ ] Brand master file (colors, typography, components)
- [ ] Thumbnail template (5 variants, auto-layout)
- [ ] Channel banner (responsive)
- [ ] Lower thirds (mogrt for Premiere/After Effects)
- [ ] Intro/outro animations (After Effects/Lottie)
- [ ] Social media templates (Twitter, LinkedIn, Instagram)
- [ ] Presentation template (for slides)
- [ ] Merch concepts (stickers, shirts)

### Code Snippet Styling (Carbon.now.sh Preset)
- Theme: One Dark (modified: bg #0A0F1A, accent #00D4FF)
- Font: JetBrains Mono
- Window: Sharp corners
- Padding: 16px
- Line numbers: On
- Export: 2x PNG

### Icon Set
- Use: Lucide Icons (consistent stroke weight 2px)
- Custom: Atom icon (SVG, multiple weights)

---

## ✅ Brand Compliance Checklist (Per Asset)

- [ ] Colors from palette only
- [ ] Fonts: Space Grotesk / Inter / JetBrains Mono only
- [ ] Spacing: 4px base unit
- [ ] Border radius: 0/4/8/16/9999 only
- [ ] Logo clear space: 1x logo height on all sides
- [ ] No stretched logos
- [ ] Dark mode first (light mode as variant)
- [ ] Code/terminal: Monospace, syntax highlighted
- [ ] Numbers: JetBrains Mono, tabular figures
- [ ] Accessibility: WCAG AA contrast (4.5:1 text, 3:1 UI)

---

## 📂 Asset Organization

```
brand/
├── logos/
│   ├── xenondevs-full.svg
│   ├── xenondevs-icon.svg
│   ├── xenondevs-horizontal.svg
│   └── favicon.ico
├── colors/
│   ├── palette.ase          # Adobe Swatch
│   ├── palette.json         # Figma/Sketch
│   └── tailwind.config.js   # CSS vars
├── fonts/
│   ├── SpaceGrotesk/
│   ├── Inter/
│   └── JetBrainsMono/
├── templates/
│   ├── thumbnail-v1.fig     # Face + Result
│   ├── thumbnail-v2.fig     # Before/After
│   ├── thumbnail-v3.fig     # Code Closeup
│   ├── thumbnail-v4.fig     # Question
│   ├── thumbnail-v5.fig     # Shorts Vertical
│   ├── channel-banner.fig
│   ├── lower-thirds.mogrt
│   ├── intro-outro.aep
│   └── social-post.fig
├── icons/
│   ├── atom.svg
│   ├── play.svg
│   ├── github.svg
│   ├── twitter.svg
│   ├── linkedin.svg
│   ├── discord.svg
│   └── newsletter.svg
└── guidelines/
    └── BRAND_GUIDELINES.md  # This file
```

---

*Version 1.0 - 2026-12-02*
*Next review: 2027-01-02*
*Channel: XenonDevs*