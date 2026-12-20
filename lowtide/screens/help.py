from __future__ import annotations

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import VerticalScroll
from textual.screen import Screen
from textual.widgets import Static

# Keep in sync with the Keybindings table in README.md. Some keys are handled
# in on_key (track_list.py) rather than as Bindings, so this can't be built
# from BINDINGS.
KEYS: list[tuple[str, list[tuple[str, str]]]] = [
    ("Playback", [
        ("space", "Play / Pause"),
        ("n / p", "Next / previous track"),
        ("] / [", "Volume up / down"),
        ("s", "Cycle shuffle (off → random → favourites → discovery)"),
        ("r", "Toggle repeat"),
        ("x", "Toggle crossfade"),
        ("l", "Love / unlove current track"),
    ]),
    ("Tracks and lists", [
        ("a", "Add focused track to queue"),
        ("A", "Add all tracks in this view to queue"),
        ("R", "Start radio from focused track"),
        ("S", "Cycle favourite album sort order"),
        ("D", "Cycle Adventure Dial (radio / genre / Orbit)"),
        ("G", "Toggle heatmap scale (Listening Journey)"),
    ]),
    ("Orbit", [
        ("O", "Open Orbit for the current artist (artist page)"),
        ("enter / backspace", "Re-centre on selected artist / step back"),
        ("o / c", "Open selected artist's page / re-centre on what's playing"),
    ]),
    ("Panels", [
        ("q", "Toggle queue panel"),
        ("e", "Toggle EQ visualiser"),
        ("y", "Toggle lyrics"),
    ]),
    ("Navigation", [
        ("↓ / ↑", "Tab bar ↔ list"),
        ("escape", "Back"),
        ("ctrl+s", "Search"),
        ("ctrl+l", "Library"),
        ("?", "This help"),
        ("ctrl+q", "Quit"),
    ]),
]


def help_text() -> str:
    width = max(len(key) for _, keys in KEYS for key, _ in keys) + 2
    parts = []
    for section, keys in KEYS:
        parts.append(f"[b $accent]{section}[/]")
        parts += [f"  [b]{key:<{width}}[/b]{desc}" for key, desc in keys]
        parts.append("")
    parts.append("[dim]? or escape to close[/dim]")
    return "\n".join(parts)


class HelpScreen(Screen):
    """Full-screen list of keyboard shortcuts. Full-screen rather than a
    modal over the app, so the album art (Sixel / kitty graphics) is painted
    over instead of showing through."""

    DEFAULT_CSS = """
    HelpScreen {
        align: center middle;
    }
    HelpScreen VerticalScroll {
        width: auto;
        max-width: 100%;
        height: auto;
        max-height: 100%;
        border: round $accent;
        border-title-color: $accent;
        padding: 1 2;
    }
    HelpScreen Static {
        width: auto;
    }
    """

    BINDINGS = [
        Binding("escape", "dismiss", "Close", show=False),
        Binding("question_mark", "dismiss", "Close", show=False),
    ]

    def compose(self) -> ComposeResult:
        with VerticalScroll() as box:
            box.border_title = "Keyboard shortcuts"
            yield Static(help_text())
