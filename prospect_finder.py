"""
Healthcare IT Prospect Finder

Searches LinkedIn Jobs for clinical data management / health IT roles,
extracts company info, and finds decision-maker contacts.
"""

import asyncio
import json
import os

from dotenv import load_dotenv

from browser_use import Agent, Browser, ChatBrowserUse

load_dotenv()

TASK = """
Search LinkedIn Jobs (https://www.linkedin.com/jobs/) for healthcare IT roles that indicate a company needs clinical data management help.

Search for these keywords one at a time:
1. "clinical data management"
2. "openEHR"
3. "HL7 integration"

For each search:
- Look at the first 5 job results
- For each job, extract:
  - Company name
  - Job title
  - Location
  - Company size (if visible on the job listing or company page)
  - Link to the job posting

Combine all results, remove duplicates (same company), and return the final list as JSON in this format:

[
  {
    "company": "Company Name",
    "job_title": "The role they're hiring for",
    "location": "City, Country",
    "company_size": "e.g. 51-200 employees",
    "job_url": "https://linkedin.com/jobs/view/..."
  }
]

Only include results from small to medium companies (under ~500 employees if size is visible).
Skip large enterprises like Oracle, SAP, Epic Systems, etc.
"""


async def main():
    profile_id = os.environ.get("BROWSER_USE_PROFILE_ID")
    if not profile_id:
        print("Error: BROWSER_USE_PROFILE_ID not set in .env")
        print("See README.md for how to sync your LinkedIn cookies to a cloud profile.")
        return

    browser = Browser(
        use_cloud=True,
        profile_id=profile_id,
    )
    llm = ChatBrowserUse()

    agent = Agent(
        task=TASK,
        llm=llm,
        browser=browser,
        generate_gif=True,
    )

    history = await agent.run()

    result = history.final_result()
    if result:
        print("\n=== PROSPECTS FOUND ===\n")
        print(result)

        # Try to save as JSON
        try:
            prospects = json.loads(result)
            with open("prospects.json", "w") as f:
                json.dump(prospects, f, indent=2)
            print(f"\nSaved {len(prospects)} prospects to prospects.json")
        except json.JSONDecodeError:
            with open("prospects.txt", "w") as f:
                f.write(result)
            print("\nSaved raw results to prospects.txt")
    else:
        print("No results returned.")


if __name__ == "__main__":
    asyncio.run(main())
