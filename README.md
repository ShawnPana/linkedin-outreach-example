# Prospect Finder

Automated LinkedIn job board prospecting using [browser-use](https://github.com/browser-use/browser-use). Searches for healthcare IT roles (clinical data management, openEHR, HL7) and extracts company info from job listings — turning hiring signals into sales prospects.

## How it works

1. A browser-use agent opens LinkedIn Jobs in a cloud browser (authenticated via your cookie profile)
2. Searches for configurable keywords one at a time
3. Extracts company name, job title, location, company size, and job URL from each listing
4. Filters out large enterprises (Oracle, SAP, Epic, etc.)
5. Outputs deduplicated results as JSON

## Setup

### Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) package manager
- A [Browser Use Cloud](https://cloud.browser-use.com) API key
- A LinkedIn account (for authenticated job searching)
- [browser-use CLI](https://github.com/browser-use/browser-use) installed (for cookie syncing)

### 1. Install dependencies

```bash
cd outreach
uv sync
```

### 2. Set up your environment

Copy the example env file and fill in your values:

```bash
cp .env.example .env
```

Then edit `.env`:

```
BROWSER_USE_API_KEY=your-api-key-here
BROWSER_USE_PROFILE_ID=your-cloud-profile-id-here
```

Get your API key at https://cloud.browser-use.com/dashboard/settings?tab=api-keys&new

The profile ID comes from step 3 below.

### 3. Sync your LinkedIn cookies to a cloud profile

LinkedIn requires authentication to search jobs. You need to sync cookies from whichever local Chrome profile is logged into LinkedIn.

#### Option A: Using browser-use CLI with Claude Code

If you have the browser-use CLI and Claude Code, just ask:

> "Sync my LinkedIn cookies to a cloud profile"

Claude Code will figure out which Chrome profile has your LinkedIn session and run the sync for you.

#### Option B: Manual setup

1. Find which Chrome profile is logged into LinkedIn:

   ```bash
   browser-use -b real profile list
   ```

2. Verify it has LinkedIn cookies:

   ```bash
   browser-use -b real profile cookies "Your Profile Name"
   ```

   Look for `linkedin.com` in the output.

3. Sync those cookies to a cloud profile:

   ```bash
   BROWSER_USE_API_KEY=your-key browser-use profile sync --from "Your Profile Name" --domain linkedin.com
   ```

4. Copy the cloud profile ID from the output and set it as `BROWSER_USE_PROFILE_ID` in your `.env` file.

### 4. Customize the search (optional)

Edit the `TASK` string in `prospect_finder.py` to change:

- **Search keywords** — swap "clinical data management", "openEHR", "HL7 integration" for your industry
- **Number of results** — change "first 5 job results" to however many you want
- **Company size filter** — adjust the "under ~500 employees" threshold
- **Excluded companies** — add or remove enterprises to skip

## Usage

```bash
uv run python prospect_finder.py
```

The agent runs in the cloud. You'll see a live URL in the output where you can watch it work in real time:

```
Live URL: https://live.browser-use.com?wss=...
```

Results are saved to `prospects.json` (or `prospects.txt` if the output isn't valid JSON). A GIF recording of the agent's run is also generated.

## Notes

- **Cookie expiration**: LinkedIn cookies expire over time. If the agent gets a login page instead of search results, re-sync your cookies (repeat step 3).
- **Rate limiting**: LinkedIn may throttle or block automated access. Don't run this too frequently.
- **Customization**: The `TASK` string is just a natural language prompt — you can modify it however you want. The agent figures out the clicks and navigation on its own.
