"""Personal website client for publishing and managing content."""


class WebsiteClient:
    """Handles personal website interactions.

    Supports:
    - Publishing blog posts
    - Generating/updating RSS feed
    - Managing SEO metadata
    """

    def __init__(self, config: dict):
        self.config = config

    def publish_post(self, title: str, content: str, metadata: dict | None = None) -> dict:
        raise NotImplementedError

    def update_rss(self) -> str:
        raise NotImplementedError
