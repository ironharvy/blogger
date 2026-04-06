"""Application settings and platform configuration."""

import os

PLATFORMS = {
    "twitter": {
        "api_key": os.getenv("TWITTER_API_KEY"),
        "api_secret": os.getenv("TWITTER_API_SECRET"),
        "access_token": os.getenv("TWITTER_ACCESS_TOKEN"),
        "access_secret": os.getenv("TWITTER_ACCESS_SECRET"),
    },
    "patreon": {
        "access_token": os.getenv("PATREON_ACCESS_TOKEN"),
        "campaign_id": os.getenv("PATREON_CAMPAIGN_ID"),
    },
    "website": {
        "base_url": os.getenv("WEBSITE_BASE_URL"),
        "deploy_method": os.getenv("WEBSITE_DEPLOY_METHOD", "git"),
    },
    "substack": {
        "publication_url": os.getenv("SUBSTACK_URL"),
        "email": os.getenv("SUBSTACK_EMAIL"),
    },
}
