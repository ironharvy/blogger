"""Twitter/X platform client for scheduling and posting content."""


class TwitterClient:
    """Handles Twitter/X API interactions.

    Supports:
    - Posting tweets and threads
    - Scheduling posts
    - Cross-posting links from other platforms
    """

    def __init__(self, config: dict):
        self.config = config

    def post_tweet(self, text: str) -> dict:
        raise NotImplementedError

    def post_thread(self, tweets: list[str]) -> list[dict]:
        raise NotImplementedError

    def schedule_tweet(self, text: str, publish_at: str) -> dict:
        raise NotImplementedError
