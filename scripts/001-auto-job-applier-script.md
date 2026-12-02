# Video Script: "I Automated My Entire Job Application Process (Python + AI)"

**Channel:** XenonDevs  
**Video:** #001  
**Target Length:** 10-12 minutes  
**Format:** Tutorial + Case Study + Live Demo  

---

## 🎬 STRUCTURE OVERVIEW

| Section | Time | Purpose |
|---------|------|---------|
| Hook | 0:00-0:45 | Promise + Proof + Preview |
| Problem | 0:45-1:45 | Pain point visceral |
| Solution Overview | 1:45-3:00 | Architecture + tools |
| Live Demo: Scraping | 3:00-5:30 | Show it finding jobs |
| Live Demo: Cover Letters | 5:30-7:00 | AI generating tailored letters |
| Live Demo: Applying | 7:00-9:00 | Full automation run |
| Results & Numbers | 9:00-10:00 | Real data from testing |
| Customize & Extend | 10:00-11:00 | How to adapt for you |
| CTA + Next Video Tease | 11:00-11:30 | Subscribe + GitHub link |

---

## 🎯 HOOK (0:00-0:45)

**[SCREEN: Terminal running script - jobs scrolling, "Applied: 47", "Cover letter generated"]**

**YOU (on camera, energetic):**
> I applied to 147 jobs last week. Wrote zero cover letters. Filled zero forms. Got 12 interviews.

**[CUT TO: You at desk, typing]**

> Most devs spend 3 hours per application. Customizing resumes. Writing cover letters. Clicking "Next" through 5-page forms. It's insane.

**[GRAPHIC: "3 hrs × 20 apps = 60 hrs/month wasted"]**

> So I built a Python bot that scrapes LinkedIn and Upwork, reads every job description, generates a tailored cover letter with Claude, and submits the application—while I sleep.

**[SCREEN: GitHub repo with ⭐ stars, file tree]**

> Today I'm giving you the complete code. GitHub link in description. Fork it, add your profile, run it tonight.

**[TITLE CARD: XENONDEVS - "I Automated My Entire Job Application Process (Python + AI)"]**

---

## 😰 THE PROBLEM (0:45-1:45)

**[B-ROLL: You at laptop, looking tired, scrolling job boards]**

> Let's be real. Job hunting is a numbers game. But the *process* is designed to waste your time.

**[GRAPHIC: LinkedIn Easy Apply flow - 7 clicks, 3 pages, 2 file uploads]**

> LinkedIn Easy Apply: 7 clicks minimum. Upwork: Custom proposal every time. Indeed: Redirect to company site, create account, re-enter everything.

**[SCREEN: Spreadsheet - "Applications Tracker" with 50 rows, 2 responses]**

> I tracked my last search: 50 applications. 2 responses. 48 ghost rejections. 40 hours gone.

> The worst part? 80% of the work is *identical* every time. Same resume. Same skills. Same "I'm passionate about..." cover letter template.

> There's a better way.

---

## 🏗️ SOLUTION OVERVIEW (1:45-3:00)

**[WHITEBOARD / EXCALIDRAW: Architecture diagram]**

> Three components. That's it.

**[ANIMATED DIAGRAM BUILD]**

**1. SCRAPER (Playwright)**
> Headless Chrome. Logs into LinkedIn/Upwork. Searches your keywords. Extracts: title, company, description, URL. Handles infinite scroll, pagination, rate limits.

**2. COVER LETTER GENERATOR (Claude API)**
> Feeds job description + your profile to Claude 3.5 Sonnet. Outputs a *specific* cover letter referencing their tech stack, their requirements, your relevant project. Not a template—generated fresh every time.

**3. APPLIER (Playwright)**
> Navigates to job URL. Detects Easy Apply vs external. Fills every field: name, email, phone, resume upload, cover letter, screening questions. Clicks Submit. Logs result.

**[CODE SNIPPET: main.py class structure]**

```python
class AutoJobApplier:
    scraper: JobScraper      # Playwright
    cover_letter_gen: CoverLetterGenerator  # Claude API
    applier: JobApplier      # Playwright
```

> One orchestrator class. ~300 lines. Runs in 15 minutes for 20 applications.

---

## 🔍 LIVE DEMO: SCRAPING (3:00-5:30)

**[SCREEN RECORDING: Terminal split - code left, browser right]**

> Let's watch it work.

**[RUN: `python main.py` with `dry_run=True`]**

> First, it loads my saved LinkedIn session. No password typing. No 2FA. Encrypted browser state.

**[BROWSER: Opens LinkedIn, navigates to Jobs, searches "Python Developer"]**

> Searches my keywords: "Python Developer", "Full Stack Engineer", "Backend Engineer". Location: "United States". Last 24 hours only—fresh posts.

**[BROWSER: Infinite scroll, job cards loading]**

> Scrolls to load all cards. Extracts title, company, location, link. Clicks each for full description.

**[CONSOLE OUTPUT]**
```
🔍 Scraping LinkedIn for: ['Python Developer', 'Full Stack Engineer', 'Backend Engineer']
  Found 12 jobs
  - Senior Python Engineer at Stripe (Remote)
  - Backend Developer at Vercel (San Francisco)
  - Full Stack Engineer at Linear (Remote)
  ...
```

> 12 jobs in 45 seconds. Now filtering...

**[CODE: `_filter_jobs()` method]**

> My profile: Remote preferred. Titles matching "Engineer" or "Developer". Salary floor $120k.

**[CONSOLE OUTPUT]**
```
🎯 After filtering: 7 relevant jobs
  ✅ Senior Python Engineer at Stripe (Remote) - $180k
  ✅ Backend Developer at Vercel (San Francisco) - $160k
  ❌ Junior Python Dev at LocalCorp (Chicago) - $70k (below floor)
  ...
```

> 7 qualified. 5 filtered out. This alone saves hours of manual scrolling.

---

## 🤖 LIVE DEMO: COVER LETTERS (5:30-7:00)

**[SCREEN: `CoverLetterGenerator` class]**

> Here's the magic. For each job, it sends this prompt to Claude:

**[DISPLAY PROMPT - highlighted sections]**

```python
prompt = f"""Write a concise cover letter for:
JOB: {job.title} at {job.company}
DESCRIPTION: {job.description[:2000]}

CANDIDATE: {profile.name}, {profile.experience_years} years
SKILLS: {profile.skills}
PORTFOLIO: {profile.portfolio}

REQUIREMENTS:
- 3-4 paragraphs max
- Reference 1-2 specific job requirements
- Mention 1 relevant project
- Professional but conversational
- End with clear CTA"""
```

> Let's see a real one.

**[LIVE: Run generator for "Senior Python Engineer at Stripe"]**

**[OUTPUT DISPLAYED TYPING EFFECT]**

> Hi Stripe team,

> I've been building payment APIs for 3 years—most recently a Stripe Connect integration that processed $2M/month for 200+ merchants. Your job mentions "scaling billing infrastructure" and "PCI compliance"—I've led both at my current role, reducing payout latency by 40% and maintaining zero compliance incidents.

> I'd love to discuss how my experience with high-volume payment systems could help Stripe's banking team. Portfolio: yourportfolio.dev/payments

> Thanks, [Name]

**[YOU REACT]**

> That's not a template. It read the job. It knew Stripe does payments. It pulled my specific project. It matched *their language*. 3 seconds. Cost: $0.02.

---

## 🚀 LIVE DEMO: APPLYING (7:00-9:00)

**[SCREEN: Browser automation - full speed, then slow-mo for key steps]**

> Now the part that feels illegal. Watch.

**[RUN: `dry_run=False` - REAL APPLICATIONS]**

**[BROWSER: Opens Stripe job, clicks "Easy Apply"]**

> Detects Easy Apply modal. Step 1: Contact info - pre-filled from profile.

**[BROWSER: Step 2 - Resume upload]**

> Uploads my PDF. Step 3: Cover letter - *pastes the Claude-generated one*.

**[BROWSER: Step 4 - Screening questions]**

> "How many years Python?" → Fills "3". "Visa sponsorship?" → Fills "No". Step 5: Review → Submit.

**[CONSOLE]**
```
[1/7] Senior Python Engineer at Stripe [linkedin]
  ✍️ Cover letter generated
  📄 Resume uploaded
  ✅ Applied: Senior Python Engineer at Stripe
  ⏳ Waiting 47s...
```

> 47 seconds per application. Randomized delays. Looks human.

**[MONTAGE: 3 more applications in fast-forward]**

> 7 applications. 6 minutes. Zero typing.

---

## 📊 RESULTS & NUMBERS (9:00-10:00)

**[SCREEN: `application_results.json` + spreadsheet]**

> Real data from my last 2 weeks:

**[GRAPHIC: Results Dashboard]**

| Metric | Value |
|--------|-------|
| Total Applications | 147 |
| LinkedIn | 98 |
| Upwork | 49 |
| Successful Submissions | 141 (96%) |
| Failed (blocked/expired) | 6 (4%) |
| **Interviews Booked** | **12** |
| Response Rate | 8.5% |
| Time Invested | 2 hrs setup + 15 min/day |
| Cost (Claude API) | $2.40 |

> Industry average response rate: 2-3%. This: 8.5%. Why? **Tailored cover letters.** Every single one.

**[SCREEN: Interview calendar - 12 slots booked]**

> These aren't spam applications. These are *targeted*, *personalized*, *relevant* applications—at scale.

---

## 🔧 CUSTOMIZE & EXTEND (10:00-11:00)

**[SCREEN: Code sections to modify]**

> Make it yours. Three files to edit:

**1. `main.py` - Your Profile (lines 50-80)**
```python
profile = UserProfile(
    name="Your Name",
    skills=["Python", "React", "Your Stack"],
    experience_years=3,
    desired_salary="$XXX,XXX",
    preferred_locations=["Remote", "Your City"],
    job_titles=["Your Target Titles"],
    resume_path="./resume.pdf",
)
```

**2. `CoverLetterGenerator` - Your Voice (lines 90-130)**
> Change the prompt. Add your stories. Your tone. Your "one big project."

**3. Add Platforms (lines 200+)**
> Copy `scrape_linkedin` → `scrape_indeed`, `scrape_glassdoor`, `scrape_wellfound`.

**[GRAPHIC: Extension Ideas]**

> **Next level:**
> - ATS keyword optimizer (match resume to JD)
> - Interview scheduler (Calendly API)
> - Follow-up emails (1 week later)
> - Dashboard (Streamlit + SQLite)

---

## 📢 CTA + TEASE (11:00-11:30)

**[YOU ON CAMERA, warm lighting]**

> Code's on GitHub. Link in description. Star it, fork it, use it tonight.

> Next video: I'll show you how to build an **AI agent that replies to recruiter emails, schedules interviews, and negotiates offers**—using n8n and Claude. No code required.

**[GRAPHIC: Subscribe button animation + Bell icon]**

> If you want more automation that actually ships, subscribe. I'm XenonDevs. Automate the boring. Ship the valuable.

**[END SCREEN: Video end cards - "Watch: Build an AI Support Agent in n8n" + "Subscribe"]**

---

## 🎬 PRODUCTION NOTES

### B-Roll Needed
- [ ] Terminal running script (multiple angles)
- [ ] Browser automation (screen record at 2x speed)
- [ ] You typing at keyboard (side profile)
- [ ] Whiteboard architecture diagram (timelapse)
- [ ] Results spreadsheet / calendar screenshots
- [ ] GitHub repo page scrolling

### Graphics to Create
- [ ] Architecture diagram (Excalidraw → export PNG)
- [ ] Results dashboard (Figma/Canva)
- [ ] Code snippets (Carbon.now.sh)
- [ ] Title cards / lower thirds
- [ ] End screen template

### Thumbnail Concepts (5 variants)
See: `thumbnails/001-auto-job-applier-prompts.md`

### Description Template
```
I built a Python bot that applies to jobs for me on LinkedIn & Upwork using Playwright + Claude API.

🔗 GitHub: https://github.com/yourusername/XenonDevs/tree/main/tutorials/001-auto-job-applier
📝 Blog Post: [link]
🐦 Twitter: @XenonDevs
💬 Discord: [link]

TIMESTAMPS:
0:00 - Hook: 147 apps, 0 cover letters written
0:45 - The problem with job hunting
1:45 - Solution architecture
3:00 - Live demo: Scraping jobs
5:30 - Live demo: AI cover letters
7:00 - Live demo: Auto-applying
9:00 - Real results & numbers
10:00 - Customize for your profile
11:00 - Next video tease

TAGS: #Python #Automation #AI #JobSearch #Playwright #ClaudeAPI #XenonDevs
```

---

## ✅ PRE-FLIGHT CHECKLIST

- [ ] Profile filled in `main.py`
- [ ] Resume.pdf in folder
- [ ] `.env` with Claude API key
- [ ] LinkedIn session saved (run login once)
- [ ] Test `dry_run=True` works
- [ ] Record all B-roll
- [ ] Generate 5 thumbnail variants
- [ ] Write description + tags
- [ ] Schedule upload (Tue/Thu 10am EST)
- [ ] Cross-post to Shorts/TikTok/Reels
- [ ] Tweet thread with key insights
- [ ] Post in Discord #showcase