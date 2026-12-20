from __future__ import annotations

from lowtide.recommender import DiscoveryMode, Recommender

from conftest import make_track


class _Store:
    def __init__(self, counts=None):
        self._counts = counts or {}

    def get(self, track):
        return self._counts.get(track.id, 0)


class _Client:
    def __init__(self, radio=None, fail=False):
        self._radio, self._fail = radio or [], fail
        self.fallback_used = False

    def get_track_radio(self, track, limit=100):
        if self._fail:
            raise RuntimeError("no radio")
        return track.get_track_radio(limit=limit)

    def get_artist_albums(self, artist):
        self.fallback_used = True
        return []


def _seed(radio):
    seed = make_track(1)
    seed.get_track_radio = lambda limit=100: radio
    return seed


def test_tidal_radio_without_lastfm():
    radio = [make_track(1), make_track(2, artist="Other"), make_track(3)]
    rec = Recommender(None, _Store(), _Client())
    tracks, nudge = rec.build_track_radio(_seed(radio), n=25)
    assert [t.id for t in tracks] == [2, 3]  # seed left out, TIDAL order kept
    assert nudge is None


def test_adventurous_puts_least_heard_first():
    radio = [make_track(2), make_track(3)]
    rec = Recommender(None, _Store({2: 50, 3: 0}), _Client())
    tracks, _ = rec.build_track_radio(_seed(radio), mode=DiscoveryMode.ADVENTUROUS)
    assert [t.id for t in tracks] == [3, 2]


def test_falls_back_when_tidal_radio_fails():
    client = _Client(fail=True)
    rec = Recommender(None, _Store(), client)
    tracks, nudge = rec.build_track_radio(_seed([]))
    assert client.fallback_used and nudge


def test_local_track_skips_tidal_radio():
    client = _Client()
    rec = Recommender(None, _Store(), client)
    rec.build_track_radio(make_track(1))  # no get_track_radio attribute
    assert client.fallback_used
