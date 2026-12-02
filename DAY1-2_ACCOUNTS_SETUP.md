# Day 1-2: Accounts & Infrastructure Setup

**Time needed:** 30-45 minutes  
**Prerequisites:** None

---

## 1. GOOGLE ACCOUNT + YOUTUBE CHANNEL

### Step 1: Create Google Account
1. Go to: **https://accounts.google.com/signup**
2. **Name:** `XenonDevs` (First: Xenon, Last: Devs)
3. **Username:** `xenondevs` (try `@gmail.com` first)
   - If taken: `xenondevs.yt`, `xenondevs.channel`, `thexenondevs`, `xenondevs.ai`
4. **Password:** Use password manager (16+ chars, unique)
5. **Recovery email:** Your personal email
6. **Phone:** Your number (for 2FA)
7. **Birthday:** Your real birthday (age-gating)
8. **Gender:** Prefer not to say

### Step 2: Secure the Account (DO THIS NOW)
1. **Security → 2-Step Verification** → ON (Authenticator app > SMS)
2. **Security → Passkeys** → Create one (more secure than password)
3. **Security → Recovery email** → Verify it works
4. **Data & Privacy → Delete activity** → Auto-delete: 3 months

### Step 3: Create YouTube Channel
1. Go to: **https://youtube.com** (signed in as xenondevs@gmail.com)
2. Click profile icon → **"Create a channel"**
3. **Name:** `XenonDevs`
4. **Handle:** `@XenonDevs` (check availability)
   - If taken: `@XenonDevsYT`, `@XenonDevsAI`, `@RealXenonDevs`
5. **Upload profile pic:** Use atom icon (create later, use placeholder for now)
6. **Description:** Paste from below

### Step 4: Channel Description (Copy-Paste)
```
XenonDevs — Automate the boring. Ship the valuable.

AI automation for developers + Python scripts that make money.

🔧 What you'll learn:
• AI coding tools (Cursor, Claude Code, Copilot)
• Python automation (job apps, leads, data, monitoring)
• n8n/Make workflows (self-hosted, AI agents)
• Build & sell micro-SaaS (48hr builds, boilerplates)
• Honest tool reviews (I test so you don't have to)

📅 New videos: Tue/Thu 10am EST + Daily Shorts
💻 Code: github.com/yourusername/XenonDevs
🐦 Twitter: @XenonDevs
💬 Discord: [link soon]
📧 Newsletter: [link soon]

Business: hello@xenondevs.com (future)
```

### Step 5: Channel Customization
1. **Customization → Basic Info:**
   - Add links: GitHub, Twitter, Discord (when ready)
   - Contact email: `xenondevs@gmail.com` (for now)
2. **Customization → Branding:**
   - Profile picture: 800x800 (atom icon - create in Step 8)
   - Banner: 2560x1440 (create in Step 8)
   - Watermark: 150x150 (atom icon, subscribe)
3. **Customization → Layout:**
   - Featured sections: "Uploads", "Shorts", "Live" (later)
   - Channel trailer: "Coming soon" (Video #1)

---

## 2. GITHUB REPO

### Step 1: Create Repository
1. Go to: **https://github.com/new**
2. **Owner:** Your personal account
3. **Repository name:** `XenonDevs`
4. **Description:** `AI Automation for Developers + Python Scripts That Make Money | youtube.com/@XenonDevs`
5. **Visibility:** Public
6. **Initialize:** DO NOT check any boxes (we'll push existing files)
7. Click **Create repository**

### Step 2: Push Local Files
```bash
# Open terminal in the project folder
cd "C:\Users\Pcc\Documents\YouTube Project\XenonDevs"

# Initialize git
git init
git branch -M main

# Add all files
git add .

# First commit
git commit -m "feat: initial XenonDevs launch kit

- Brand guidelines (colors, fonts, video specs)
- Video #1: Auto Job Applier (Playwright + Claude API)
- Complete 11-min script with timestamps
- 5 thumbnail variants (DALL-E 3 prompts)
- 7 AI team prompts (Claude Projects)
- 7-day launch checklist

Channel: youtube.com/@XenonDevs"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/XenonDevs.git

# Push
git push -u origin main
```

### Step 3: Repo Settings
1. **Settings → General:**
   - Description + Website: `https://youtube.com/@XenonDevs`
   - Topics: `python`, `automation`, `ai`, `playwright`, `claude`, `n8n`, `youtube`, `tutorials`
2. **Settings → Branches → Branch protection:**
   - Require PR reviews: 1
   - Require status checks: (add CI later)
3. **Settings → Pages:**
   - Source: Deploy from branch → `main` → `/ (root)`
   - Custom domain: `xenondevs.com` (when you buy it)

---

## 3. CLAUDE API KEY

### Step 1: Get API Key
1. Go to: **https://console.anthropic.com**
2. Sign in with your Anthropic account (or create one)
3. **Settings → API Keys → Create Key**
4. Name: `XenonDevs-Youtube`
5. **Copy the key** (starts with `sk-ant-api03-...`)
6. **Save it securely** (password manager)

### Step 2: Create Local .env
```bash
cd "C:\Users\Pcc\Documents\YouTube Project\XenonDevs\tutorials\001-auto-job-applier"
cp .env.example .env
```

Edit `.env`:
```env
CLAUDE_API_KEY=sk-ant-api03-YOUR_ACTUAL_KEY_HERE
LINKEDIN_EMAIL=your@email.com
LINKEDIN_PASSWORD=your_password
HEADLESS=false
MIN_DELAY=30
MAX_DELAY=90
MAX_LINKEDIN_JOBS=10
MAX_UPWORK_JOBS=5
```

---

## 4. BRAND ASSETS (Quick Versions)

### Option A: Canva (Fastest - 10 min)
1. Go to: **https://canva.com** → Search "YouTube banner tech"
2. Search "Logo atom" → Customize with `#00D4FF` / `#0A0F1A`
3. Export: Banner (2560x1440), Profile (800x800), Watermark (150x150)

### Option B: AI Generate (DALL-E 3)
**Profile Pic Prompt:**
```
Minimalist atom logo, nucleus with 3 electron orbitals forming abstract "X" shape, neon cyan (#00D4FF) glow on pure black (#0A0F1A) background, clean vector style, centered, 800x800, transparent background
```

**Banner Prompt:**
```
YouTube banner 2560x1440, dark gradient #0A0F1A to #131B2E, left side: atom logo with "XenonDevs" in Space Grotesk font, cyan glow, tagline "Automate the boring. Ship the valuable." in Inter font, right side: "Python • AI • Automation • n8n" small text, subtle circuit pattern overlay, safe area 1546x423 center
```

### Option C: Placeholder (Do This Now, Upgrade Later)
- Profile: Any 800x800 dark image with "XD" text
- Banner: Any 2560x1440 dark image
- **Don't let perfect block launch.**

---

## 5. VERIFICATION CHECKLIST

### Google/YouTube
- [ ] Google account created: `xenondevs@gmail.com`
- [ ] 2FA enabled (Authenticator app)
- [ ] YouTube channel created: `@XenonDevs`
- [ ] Channel description pasted
- [ ] Profile pic uploaded (placeholder OK)
- [ ] Banner uploaded (placeholder OK)
- [ ] Watermark uploaded (placeholder OK)
- [ ] Links added (GitHub URL)

### GitHub
- [ ] Repo created: `github.com/YOUR_USERNAME/XenonDevs`
- [ ] Local files pushed to `main`
- [ ] Description + topics added
- [ ] GitHub Pages enabled (optional)

### API Keys
- [ ] Claude API key created
- [ ] `.env` file created with key
- [ ] Key tested: `python -c "import anthropic; print('OK')"`

### Brand
- [ ] Profile pic (placeholder minimum)
- [ ] Banner (placeholder minimum)
- [ ] Watermark (placeholder minimum)

---

## 6. NEXT: DAY 3

Once all ✅ above, reply **"Day 3"** and we'll:
1. Create 7 Claude Projects with the prompts
2. Upload project knowledge (this repo's key files)
3. Test each AI team member with a sample task

---

## 🆘 COMMON ISSUES

| Issue | Fix |
|-------|-----|
| `@XenonDevs` taken | Try `@XenonDevsAI`, `@XenonDevsYT`, `@TheXenonDevs` |
| `xenondevs@gmail.com` taken | Try `xenondevs.yt@gmail.com`, `hello.xenondevs@gmail.com` |
| GitHub push rejected | `git pull --rebase origin main` then push |
| Claude API key invalid | Regenerate at console.anthropic.com |
| YouTube needs phone verification | Use your real number, it's required |

---

**Estimated time: 30-45 min. Do it now while momentum is high.**

**Reply "Day 1-2 done" when complete, or ask if stuck on any step.**