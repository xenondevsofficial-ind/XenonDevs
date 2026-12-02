# Auto Job Applier - XenonDevs Tutorial #001

**Video:** "I Automated My Entire Job Application Process (Python + AI)"  
**Channel:** XenonDevs  
**Difficulty:** Intermediate  
**Time to implement:** ~30 minutes

---

## 🎯 What This Does

Automates job applications on **LinkedIn** and **Upwork** using:
- **Playwright** - Browser automation (handles dynamic content, 2FA, modals)
- **Claude API** - Generates tailored cover letters per job
- **Smart filtering** - Only applies to relevant jobs matching your profile

---

## 📦 Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/XenonDevs.git
cd XenonDevs/tutorials/001-auto-job-applier

# 2. Install dependencies
pip install -r requirements.txt
playwright install chromium

# 3. Configure
cp .env.example .env
# Edit .env with your credentials

# 4. Add your resume
# Place resume.pdf in this folder

# 5. Run (first time - manual login for 2FA)
python main.py
```

---

## ⚙️ Configuration

### Required: `.env`
```env
CLAUDE_API_KEY=sk-ant-api03-xxxxxxxxxxxxxxxxxxxx
LINKEDIN_EMAIL=your@email.com
LINKEDIN_PASSWORD=your_password
```

### Required: `main.py` - Update `UserProfile`
```python
profile = UserProfile(
    name="Your Name",
    email="your@email.com",
    skills=["Python", "React", "Node.js", ...],
    experience_years=3,
    desired_salary="$150,000/year",
    preferred_locations=["Remote", "San Francisco"],
    job_titles=["Software Engineer", "Full Stack Developer", ...],
    resume_path="./resume.pdf",
    # ... other fields
)
```

---

## 🔐 First Run: Manual Login

The script saves encrypted sessions after first login:

```python
# First run only - handles 2FA manually
await bot.login_linkedin("your@email.com", "your_password")
await bot.login_upwork("your@email.com", "your_password")

# Subsequent runs - loads saved session
await bot.load_session("linkedin")
await bot.load_session("upwork")
```

**Session files created:**
- `linkedin_session.json` - Encrypted browser state
- `upwork_session.json` - Encrypted browser state

---

## 🎛️ Running Options

```python
# Full automation
await bot.run(
    linkedin_keywords=["Python Developer", "Full Stack Engineer"],
    upwork_keywords=["Python", "React", "API Development"],
    location="United States",
    max_linkedin=10,
    max_upwork=5,
    dry_run=False  # Actually applies
)

# Dry run - see what would be applied to
await bot.run(dry_run=True)
```

---

## 📊 Output

**Console:**
```
🔍 Scraping LinkedIn for: ['Python Developer', 'Full Stack Engineer']
  Found 12 jobs

🔍 Scraping Upwork for: ['Python', 'React']
  Found 8 jobs

🎯 After filtering: 7 relevant jobs

🚀 Applying to 7 jobs...

[1/7] Senior Python Engineer at TechCorp [linkedin]
  ✍️ Cover letter generated
  📄 Resume uploaded
  ✅ Applied: Senior Python Engineer at TechCorp

...

📊 APPLICATION SUMMARY
==============================
✅ Successful: 5
❌ Failed: 2
📈 Success Rate: 71%

💾 Results saved to application_results.json
```

**`application_results.json`:**
```json
{
  "applied": [...],
  "failed": [...],
  "timestamp": "2024-01-15 14:32:10"
}
```

---

## 🛡️ Safety & Ethics

### Rate Limiting (Built-in)
- 30-90 second random delays between applications
- Max 10 LinkedIn + 5 Upwork per run
- Respects platform ToS

### Filtering (Your Control)
- Only applies to jobs matching your titles
- Location preferences enforced
- Salary floor protection

### Best Practices
1. **Review cover letters** - Run `dry_run=True` first
2. **Don't spam** - Once per day max
3. **Keep resume updated** - Tailor per role type
4. **Monitor results** - Check `application_results.json`

---

## 🔧 Customization

### Add New Platforms
Extend `JobScraper` and `JobApplier` classes:
```python
async def scrape_indeed(self, keywords): ...
async def apply_indeed(self, job): ...
```

### Custom Cover Letter Prompts
Modify `CoverLetterGenerator.generate()` prompt for your style.

### Add Notifications
```python
# In _print_summary()
import smtplib
# Send email summary
# Or webhook to Discord/Slack
```

---

## 📁 File Structure

```
001-auto-job-applier/
├── main.py              # Complete automation (single file)
├── requirements.txt     # Python dependencies
├── .env.example         # Config template
├── .env                 # Your config (gitignored)
├── resume.pdf           # Your resume (gitignored)
├── linkedin_session.json    # Auto-created
├── upwork_session.json      # Auto-created
├── application_results.json # Auto-created
└── README.md            # This file
```

---

## 🐛 Troubleshooting

| Issue | Fix |
|-------|-----|
| "CLAUDE_API_KEY not found" | Add to `.env`, get from console.anthropic.com |
| LinkedIn 2FA fails | First run must be manual (`headless=False`) |
| "No apply button" | Job may not support Easy Apply; script skips |
| Playwright errors | Run `playwright install chromium` |
| Rate limited | Increase `MIN_DELAY`/`MAX_DELAY` in `.env` |

---

## 💡 Next Level Ideas (Video 2+)

1. **Multi-browser profiles** - Apply from different "personas"
2. **ATS optimization** - Keyword-match resume per job
3. **Interview scheduler** - Auto-book calendar slots
4. **Follow-up automation** - Email recruiters after 1 week
5. **Analytics dashboard** - Track applications → interviews → offers

---

## 📄 License

MIT - Free to use, modify, distribute. Attribution appreciated.

---

## 🎥 Video Reference

This code accompanies: **"I Automated My Entire Job Application Process (Python + AI)"**  
Watch: `https://youtube.com/@XenonDevs`  
Repo: `github.com/yourusername/XenonDevs`

---

*Built for developers who value their time. Automate the boring. Ship the valuable.*