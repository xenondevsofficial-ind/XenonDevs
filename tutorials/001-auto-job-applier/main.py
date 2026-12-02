#!/usr/bin/env python3
"""
XenonDevs - Auto Job Applier
Automates job applications on LinkedIn/Upwork/Indeed using browser automation + AI cover letters.

Video: "I Automated My Entire Job Application Process (Python + AI)"
Channel: XenonDevs
Repo: github.com/yourusername/XenonDevs
"""

import asyncio
import os
import json
import random
import time
from dataclasses import dataclass, asdict
from typing import List, Optional, Dict
from pathlib import Path

# Browser automation
from playwright.async_api import async_playwright, Page, Browser, BrowserContext

# AI cover letter generation
import anthropic
from dotenv import load_dotenv

# Config
load_dotenv()

@dataclass
class JobListing:
    title: str
    company: str
    location: str
    url: str
    description: str
    platform: str  # linkedin, upwork, indeed
    salary: Optional[str] = None
    posted_date: Optional[str] = None

@dataclass
class UserProfile:
    name: str
    email: str
    phone: str
    linkedin: str
    github: str
    portfolio: str
    resume_path: str
    skills: List[str]
    experience_years: int
    desired_salary: str
    preferred_locations: List[str]
    job_titles: List[str]

class CoverLetterGenerator:
    """Generate tailored cover letters using Claude."""

    def __init__(self, api_key: str):
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = "claude-3-5-sonnet-20241022"

    def generate(self, job: JobListing, profile: UserProfile) -> str:
        prompt = f"""Write a concise, compelling cover letter for this job application.

JOB:
Title: {job.title}
Company: {job.company}
Description: {job.description[:2000]}
Platform: {job.platform}

CANDIDATE:
Name: {profile.name}
Experience: {profile.experience_years} years
Skills: {', '.join(profile.skills[:10])}
Portfolio: {profile.portfolio}
GitHub: {profile.github}

REQUIREMENTS:
- 3-4 short paragraphs max
- No generic fluff ("I'm excited to apply")
- Reference 1-2 specific requirements from job description
- Mention 1 relevant project/achievement
- Professional but conversational tone
- No "Dear Hiring Manager" - use "Hi [Company] team" or similar
- End with a clear call to action (portfolio link, availability)

OUTPUT: Just the cover letter text, no markdown, no labels."""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=500,
            temperature=0.7,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.content[0].text.strip()


class JobScraper:
    """Scrape job listings from multiple platforms."""

    def __init__(self, page: Page):
        self.page = page

    async def scrape_linkedin(self, keywords: List[str], location: str, max_jobs: int = 20) -> List[JobListing]:
        jobs = []
        for keyword in keywords[:3]:  # Limit to avoid rate limits
            search_url = f"https://www.linkedin.com/jobs/search/?keywords={keyword}&location={location}&f_TPR=r86400"  # Last 24hrs
            await self.page.goto(search_url, wait_until="networkidle")
            await asyncio.sleep(random.uniform(2, 4))

            # Scroll to load more
            for _ in range(3):
                await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                await asyncio.sleep(1)

            # Extract job cards
            cards = await self.page.query_selector_all(".job-search-card, .base-search-card")
            for card in cards[:max_jobs//len(keywords)]:
                try:
                    title_el = await card.query_selector("h3, .base-search-card__title")
                    company_el = await card.query_selector("h4, .base-search-card__subtitle")
                    location_el = await card.query_selector(".job-search-card__location, .job-search-card__location")
                    link_el = await card.query_selector("a.base-card__full-link, a.job-search-card__link")

                    if title_el and company_el and link_el:
                        title = await title_el.inner_text()
                        company = await company_el.inner_text()
                        location = await location_el.inner_text() if location_el else location
                        url = await link_el.get_attribute("href")

                        # Get description (click through)
                        desc = await self._get_job_description(url) if url else ""

                        jobs.append(JobListing(
                            title=title.strip(),
                            company=company.strip(),
                            location=location.strip(),
                            url=url,
                            description=desc,
                            platform="linkedin"
                        ))
                except Exception as e:
                    print(f"Error parsing card: {e}")
                    continue

            await asyncio.sleep(random.uniform(3, 6))  # Rate limiting

        return jobs[:max_jobs]

    async def _get_job_description(self, url: str) -> str:
        try:
            await self.page.goto(url, wait_until="networkidle")
            await asyncio.sleep(1)
            desc_el = await self.page.query_selector(".description__text, .show-more-less-html__markup, #job-details")
            if desc_el:
                return await desc_el.inner_text()
        except:
            pass
        return ""

    async def scrape_upwork(self, keywords: List[str], max_jobs: int = 15) -> List[JobListing]:
        jobs = []
        for keyword in keywords[:2]:
            search_url = f"https://www.upwork.com/nx/search/jobs/?q={keyword}&sort=recency"
            await self.page.goto(search_url, wait_until="networkidle")
            await asyncio.sleep(3)

            cards = await self.page.query_selector_all("[data-test='job-tile'], .job-tile")
            for card in cards[:max_jobs//len(keywords)]:
                try:
                    title_el = await card.query_selector("h2 a, .job-title a")
                    client_el = await card.query_selector(".client-name, [data-test='client-name']")
                    budget_el = await card.query_selector(".budget, [data-test='budget']")
                    link_el = await card.query_selector("h2 a, .job-title a")

                    if title_el and link_el:
                        title = await title_el.inner_text()
                        company = await client_el.inner_text() if client_el else "Upwork Client"
                        budget = await budget_el.inner_text() if budget_el else ""
                        url = await link_el.get_attribute("href")
                        if url and not url.startswith("http"):
                            url = "https://www.upwork.com" + url

                        desc = await self._get_job_description(url) if url else ""

                        jobs.append(JobListing(
                            title=title.strip(),
                            company=company.strip(),
                            location="Remote",
                            url=url,
                            description=desc,
                            platform="upwork",
                            salary=budget.strip()
                        ))
                except Exception as e:
                    print(f"Error parsing Upwork card: {e}")
                    continue

            await asyncio.sleep(random.uniform(5, 10))

        return jobs[:max_jobs]


class JobApplier:
    """Automate application submission."""

    def __init__(self, page: Page, profile: UserProfile, cover_letter_gen: CoverLetterGenerator):
        self.page = page
        self.profile = profile
        self.cover_letter_gen = cover_letter_gen
        self.applied = []
        self.failed = []

    async def apply_linkedin(self, job: JobListing) -> bool:
        try:
            await self.page.goto(job.url, wait_until="networkidle")
            await asyncio.sleep(2)

            # Check if already applied
            applied_btn = await self.page.query_selector("button:has-text('Applied'), .jobs-apply-button--applied")
            if applied_btn:
                print(f"  ⏭ Already applied: {job.title} at {job.company}")
                return False

            # Click Apply
            apply_btn = await self.page.query_selector("button:has-text('Apply'), .jobs-apply-button")
            if not apply_btn:
                # Try Easy Apply
                apply_btn = await self.page.query_selector("button:has-text('Easy Apply')")

            if not apply_btn:
                print(f"  ❌ No apply button found: {job.title}")
                return False

            await apply_btn.click()
            await asyncio.sleep(2)

            # Handle Easy Apply modal
            await self._fill_linkedin_easy_apply(job)

            # Submit
            submit_btn = await self.page.query_selector("button:has-text('Submit application'), button[type='submit']:has-text('Submit')")
            if submit_btn:
                await submit_btn.click()
                await asyncio.sleep(2)
                print(f"  ✅ Applied: {job.title} at {job.company}")
                self.applied.append(job)
                return True

        except Exception as e:
            print(f"  ❌ Failed: {job.title} - {e}")
            self.failed.append((job, str(e)))
        return False

    async def _fill_linkedin_easy_apply(self, job: JobListing):
        """Fill LinkedIn Easy Apply form steps."""
        max_steps = 5
        for step in range(max_steps):
            await asyncio.sleep(1)

            # Check for cover letter field
            cover_letter_ta = await self.page.query_selector("textarea[name*='coverLetter'], textarea[id*='coverLetter']")
            if cover_letter_ta:
                cover_letter = self.cover_letter_gen.generate(job, self.profile)
                await cover_letter_ta.fill(cover_letter)
                print(f"    ✍️ Cover letter generated")

            # Check for resume upload
            resume_input = await self.page.query_selector("input[type='file'][accept*='pdf'], input[type='file'][accept*='doc']")
            if resume_input and self.profile.resume_path:
                await resume_input.set_input_files(self.profile.resume_path)
                print(f"    📄 Resume uploaded")

            # Click Next/Continue/Submit
            next_btn = await self.page.query_selector("button:has-text('Next'), button:has-text('Continue'), button:has-text('Review'), button:has-text('Submit application')")
            if next_btn:
                btn_text = await next_btn.inner_text()
                await next_btn.click()
                if "submit" in btn_text.lower():
                    break
                await asyncio.sleep(1.5)
            else:
                break

    async def apply_upwork(self, job: JobListing) -> bool:
        """Apply to Upwork job (requires proposal)."""
        try:
            await self.page.goto(job.url, wait_until="networkidle")
            await asyncio.sleep(3)

            # Click Submit Proposal
            propose_btn = await self.page.query_selector("button:has-text('Submit a Proposal'), button:has-text('Propose')")
            if not propose_btn:
                print(f"  ❌ No propose button: {job.title}")
                return False

            await propose_btn.click()
            await asyncio.sleep(2)

            # Fill proposal form
            cover_letter = self.cover_letter_gen.generate(job, self.profile)

            # Cover letter textarea
            proposal_ta = await self.page.query_selector("textarea[name='coverLetter'], #coverLetter, textarea[placeholder*='proposal']")
            if proposal_ta:
                await proposal_ta.fill(cover_letter)

            # Rate (if hourly)
            rate_input = await self.page.query_selector("input[name='rate'], input[placeholder*='rate']")
            if rate_input:
                await rate_input.fill(self.profile.desired_salary.replace("$", "").replace("/hr", ""))

            # Availability
            avail_select = await self.page.query_selector("select[name='availability']")
            if avail_select:
                await avail_select.select_option("asap")

            # Submit
            submit_btn = await self.page.query_selector("button:has-text('Submit Proposal'), button[type='submit']")
            if submit_btn:
                await submit_btn.click()
                await asyncio.sleep(2)
                print(f"  ✅ Proposed: {job.title} at {job.company}")
                self.applied.append(job)
                return True

        except Exception as e:
            print(f"  ❌ Failed: {job.title} - {e}")
            self.failed.append((job, str(e)))
        return False


class AutoJobApplier:
    """Main orchestrator."""

    def __init__(self, profile: UserProfile, claude_api_key: str):
        self.profile = profile
        self.claude_api_key = claude_api_key
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
        self.scraper: Optional[JobScraper] = None
        self.applier: Optional[JobApplier] = None
        self.cover_letter_gen: Optional[CoverLetterGenerator] = None

    async def __aenter__(self):
        self.cover_letter_gen = CoverLetterGenerator(self.claude_api_key)

        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(
            headless=False,  # Set True for production
            args=["--disable-blink-features=AutomationControlled"]
        )
        self.context = await self.browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        )
        self.page = await self.context.new_page()

        # Anti-detection
        await self.page.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
            window.chrome = {runtime: {}};
        """)

        self.scraper = JobScraper(self.page)
        self.applier = JobApplier(self.page, self.profile, self.cover_letter_gen)

        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.browser:
            await self.browser.close()

    async def login_linkedin(self, email: str, password: str):
        """Login to LinkedIn (manual 2FA required first run)."""
        await self.page.goto("https://www.linkedin.com/login")
        await self.page.fill("#username", email)
        await self.page.fill("#password", password)
        await self.page.click("button[type='submit']")
        await self.page.wait_for_url("https://www.linkedin.com/feed/**", timeout=60000)
        print("✅ LinkedIn login complete")

        # Save session
        await self.context.storage_state(path="linkedin_session.json")

    async def login_upwork(self, email: str, password: str):
        """Login to Upwork."""
        await self.page.goto("https://www.upwork.com/ab/account-security/login")
        await self.page.fill("#login_username", email)
        await self.page.click("button:has-text('Continue')")
        await asyncio.sleep(1)
        await self.page.fill("#login_password", password)
        await self.page.click("button:has-text('Log In')")
        await self.page.wait_for_url("**/nx/**", timeout=60000)
        print("✅ Upwork login complete")

        await self.context.storage_state(path="upwork_session.json")

    async def load_session(self, platform: str):
        """Load saved session."""
        session_file = f"{platform}_session.json"
        if os.path.exists(session_file):
            self.context = await self.browser.new_context(
                storage_state=session_file,
                viewport={"width": 1280, "height": 800}
            )
            self.page = await self.context.new_page()
            self.scraper = JobScraper(self.page)
            self.applier = JobApplier(self.page, self.profile, self.cover_letter_gen)
            print(f"✅ Loaded {platform} session")

    async def run(self,
                  linkedin_keywords: List[str] = None,
                  upwork_keywords: List[str] = None,
                  location: str = "United States",
                  max_linkedin: int = 10,
                  max_upwork: int = 5,
                  dry_run: bool = False):
        """Run the full automation."""

        all_jobs = []

        # Scrape LinkedIn
        if linkedin_keywords:
            print(f"\n🔍 Scraping LinkedIn for: {linkedin_keywords}")
            linkedin_jobs = await self.scraper.scrape_linkedin(linkedin_keywords, location, max_linkedin)
            all_jobs.extend(linkedin_jobs)
            print(f"  Found {len(linkedin_jobs)} jobs")

        # Scrape Upwork
        if upwork_keywords:
            print(f"\n🔍 Scraping Upwork for: {upwork_keywords}")
            upwork_jobs = await self.scraper.scrape_upwork(upwork_keywords, max_upwork)
            all_jobs.extend(upwork_jobs)
            print(f"  Found {len(upwork_jobs)} jobs")

        if not all_jobs:
            print("❌ No jobs found")
            return

        # Filter by preferences
        filtered_jobs = self._filter_jobs(all_jobs)
        print(f"\n🎯 After filtering: {len(filtered_jobs)} relevant jobs")

        if dry_run:
            print("\n🔍 DRY RUN - Jobs that would be applied to:")
            for job in filtered_jobs:
                print(f"  - {job.title} at {job.company} ({job.platform})")
            return

        # Apply to jobs
        print(f"\n🚀 Applying to {len(filtered_jobs)} jobs...")
        for i, job in enumerate(filtered_jobs):
            print(f"\n[{i+1}/{len(filtered_jobs)}] {job.title} at {job.company} [{job.platform}]")

            if job.platform == "linkedin":
                await self.applier.apply_linkedin(job)
            elif job.platform == "upwork":
                await self.applier.apply_upwork(job)

            # Random delay between applications
            if i < len(filtered_jobs) - 1:
                delay = random.uniform(30, 90)  # 30-90 seconds
                print(f"  ⏳ Waiting {delay:.0f}s...")
                await asyncio.sleep(delay)

        # Summary
        self._print_summary()

    def _filter_jobs(self, jobs: List[JobListing]) -> List[JobListing]:
        """Filter jobs by user preferences."""
        filtered = []
        for job in jobs:
            # Check title match
            title_match = any(
                kt.lower() in job.title.lower()
                for kt in self.profile.job_titles
            )

            # Check location (remote always passes)
            location_match = (
                job.location.lower() == "remote" or
                any(loc.lower() in job.location.lower() for loc in self.profile.preferred_locations)
            )

            # Check salary (if specified)
            salary_match = True
            if job.salary and self.profile.desired_salary:
                try:
                    job_min = int(''.join(filter(str.isdigit, job.salary.split('-')[0])))
                    desired = int(''.join(filter(str.isdigit, self.profile.desired_salary)))
                    salary_match = job_min >= desired * 0.8  # Within 20%
                except:
                    pass

            if title_match and location_match and salary_match:
                filtered.append(job)

        return filtered

    def _print_summary(self):
        print("\n" + "="*50)
        print("📊 APPLICATION SUMMARY")
        print("="*50)
        print(f"✅ Successful: {len(self.applier.applied)}")
        print(f"❌ Failed: {len(self.applier.failed)}")
        print(f"📈 Success Rate: {len(self.applier.applied) / max(1, len(self.applier.applied) + len(self.applier.failed)) * 100:.0f}%")

        if self.applier.applied:
            print("\n✅ Applied to:")
            for job in self.applier.applied:
                print(f"  - {job.title} at {job.company} ({job.platform})")

        if self.applier.failed:
            print("\n❌ Failed:")
            for job, error in self.applier.failed:
                print(f"  - {job.title} at {job.company}: {error}")

        # Save results
        results = {
            "applied": [asdict(j) for j in self.applier.applied],
            "failed": [{"job": asdict(j), "error": e} for j, e in self.applier.failed],
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        with open("application_results.json", "w") as f:
            json.dump(results, f, indent=2)
        print("\n💾 Results saved to application_results.json")


# ============================================================
# USAGE
# ============================================================

async def main():
    # ============ CONFIGURE YOUR PROFILE ============
    profile = UserProfile(
        name="Your Name",
        email="your.email@example.com",
        phone="+1-XXX-XXX-XXXX",
        linkedin="https://linkedin.com/in/yourprofile",
        github="https://github.com/yourusername",
        portfolio="https://yourportfolio.dev",
        resume_path="./resume.pdf",  # Put your resume PDF here
        skills=[
            "Python", "JavaScript", "TypeScript", "React", "Node.js",
            "PostgreSQL", "AWS", "Docker", "Git", "CI/CD",
            "REST APIs", "GraphQL", "Testing", "Microservices"
        ],
        experience_years=3,
        desired_salary="$150,000/year",
        preferred_locations=["Remote", "San Francisco", "New York", "Austin"],
        job_titles=[
            "Software Engineer", "Full Stack Developer", "Backend Engineer",
            "Python Developer", "React Developer", "Software Developer"
        ]
    )

    # ============ GET YOUR CLAUDE API KEY ============
    # 1. Go to console.anthropic.com
    # 2. Create API key
    # 3. Add to .env file: CLAUDE_API_KEY=sk-ant-...
    claude_api_key = os.getenv("CLAUDE_API_KEY")
    if not claude_api_key:
        print("❌ CLAUDE_API_KEY not found in .env")
        print("   Get one at https://console.anthropic.com")
        return

    # ============ RUN ============
    async with AutoJobApplier(profile, claude_api_key) as bot:
        # FIRST RUN: Login manually (handles 2FA)
        # await bot.login_linkedin("your@email.com", "your_password")
        # await bot.login_upwork("your@email.com", "your_password")

        # SUBSEQUENT RUNS: Load saved session
        await bot.load_session("linkedin")
        # await bot.load_session("upwork")

        # Run automation
        await bot.run(
            linkedin_keywords=["Python Developer", "Full Stack Engineer", "Backend Engineer"],
            upwork_keywords=["Python", "React", "API Development"],
            location="United States",
            max_linkedin=10,
            max_upwork=5,
            dry_run=False  # Set True to test without applying
        )


if __name__ == "__main__":
    asyncio.run(main())