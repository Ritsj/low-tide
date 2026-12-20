from __future__ import annotations

import types

from lowtide.titles import track_title


def test_version_is_included():
    t = types.SimpleNamespace(name="GOODBOUNCE", full_name="GOODBOUNCE (Akeos Remix)")
    assert track_title(t) == "GOODBOUNCE (Akeos Remix)"


def test_falls_back_to_name():
    # Local tracks and queue placeholders have no full_name.
    assert track_title(types.SimpleNamespace(name="Song")) == "Song"
    assert track_title(types.SimpleNamespace(name="Song", full_name=None)) == "Song"
    assert track_title(types.SimpleNamespace(), "?") == "?"
