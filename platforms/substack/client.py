"""Substack platform client for newsletter management."""


class SubstackClient:
    """Handles Substack interactions.

    Supports:
    - Cross-posting blog content as newsletters
    - Scheduling newsletter sends
    - Managing subscriber notifications
    """

    def __init__(self, config: dict):
        self.config = config

    def create_draft(self, title: str, content: str) -> dict:
        raise NotImplementedError

    def schedule_publish(self, draft_id: str, publish_at: str) -> dict:
        raise NotImplementedError
