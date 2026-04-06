"""Cross-platform publishing workflows."""


def publish_everywhere(title: str, content: str, platforms: list[str] | None = None):
    """Publish content across multiple platforms.

    Takes a single piece of content and distributes it to the specified
    platforms, adapting format as needed (e.g., full post for website/substack,
    thread for twitter, teaser for patreon).

    Args:
        title: Content title.
        content: The full content body.
        platforms: List of platform names to publish to.
            Defaults to all platforms if not specified.
    """
    raise NotImplementedError
