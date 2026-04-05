"""Patreon platform client for managing posts and notifications."""


class PatreonClient:
    """Handles Patreon API interactions.

    Supports:
    - Creating posts (public and tier-gated)
    - Notifying subscribers of new content
    - Managing post visibility by tier
    """

    def __init__(self, config: dict):
        self.config = config

    def create_post(self, title: str, content: str, tiers: list[str] | None = None) -> dict:
        raise NotImplementedError

    def notify_subscribers(self, post_id: str) -> dict:
        raise NotImplementedError
