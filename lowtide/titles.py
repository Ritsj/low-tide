from __future__ import annotations


def track_title(track, default: str = "") -> str:
    """Display title including the version, e.g. "GOODBOUNCE (Akeos Remix)".

    tidalapi keeps the version (remix, extended, live, ...) apart from the
    name; `full_name` joins them. Local tracks and queue placeholders only
    have `name`. Play-count keys deliberately keep using the bare `name`.
    """
    return getattr(track, "full_name", None) or getattr(track, "name", None) or default
