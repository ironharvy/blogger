# blogger

Multi-platform content automation tool for managing and cross-posting across personal accounts.

## Supported Platforms

- **Twitter/X** — Tweet scheduling, thread formatting, cross-posting links
- **Patreon** — Post creation, tier-gated content distribution, subscriber notifications
- **Personal Website** — Blog publishing, RSS generation, SEO metadata
- **Substack** — Newsletter cross-posting, scheduled sends

## Project Structure

```
blogger/
├── platforms/           # Platform-specific API clients
│   ├── twitter/         # Twitter/X integration
│   ├── patreon/         # Patreon integration
│   ├── website/         # Personal site publishing
│   └── substack/        # Substack newsletter integration
├── content/
│   ├── templates/       # Post templates per platform
│   └── drafts/          # Work-in-progress content
├── workflows/           # Cross-platform automation
├── config/              # Platform configs and settings
└── tests/               # Test suite
```

## Setup

1. Clone the repo
2. Copy `.env.example` to `.env` and fill in your API credentials
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

All platform credentials are loaded from environment variables. See `config/settings.py` for the full list.

| Variable | Platform | Description |
|---|---|---|
| `TWITTER_API_KEY` | Twitter | API key |
| `TWITTER_API_SECRET` | Twitter | API secret |
| `TWITTER_ACCESS_TOKEN` | Twitter | OAuth access token |
| `TWITTER_ACCESS_SECRET` | Twitter | OAuth access secret |
| `PATREON_ACCESS_TOKEN` | Patreon | Creator access token |
| `PATREON_CAMPAIGN_ID` | Patreon | Campaign ID |
| `WEBSITE_BASE_URL` | Website | Site base URL |
| `WEBSITE_DEPLOY_METHOD` | Website | Deploy method (default: `git`) |
| `SUBSTACK_URL` | Substack | Publication URL |
| `SUBSTACK_EMAIL` | Substack | Account email |

## Automation Philosophy

The goal is **partial automation** — handle the repetitive mechanics while keeping creative control manual:

| What gets automated | What stays manual |
|---|---|
| Scheduling and posting | Content creation and voice |
| Cross-platform formatting | Final review before publish |
| Link sharing and notifications | Audience engagement |
| RSS/SEO metadata | Design and curation |
