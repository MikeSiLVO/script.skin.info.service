"""ListenBrainz artists similar to a given one, from what the same people listen to."""
from __future__ import annotations

import threading
from typing import Final, Optional

from lib.data.api.client import ApiSession

_ALGORITHM: Final = ("session_based_days_7500_session_300_contribution_5_threshold_10"
                     "_limit_100_filter_True_skip_30")


class ApiListenBrainz:
    """ListenBrainz dataset client; needs no key."""

    BASE_URL = "https://labs.api.listenbrainz.org"

    def __init__(self):
        self.session = ApiSession(
            service_name="ListenBrainz",
            base_url=self.BASE_URL,
            timeout=(5.0, 15.0),
            max_retries=2,
            backoff_factor=1.0,
            rate_limit=(1, 1.0),
            default_headers={
                "Accept": "application/json"
            }
        )

    def get_similar_artists(self, artist_mbid: str, abort_flag=None) -> Optional[dict]:
        """Get up to 100 similar artists under `artists`, closest first, or None."""
        data = self.session.get("/similar-artists/json",
                                params={"artist_mbids": artist_mbid, "algorithm": _ALGORITHM},
                                abort_flag=abort_flag)
        return {"artists": data} if isinstance(data, list) else None


_SHARED: Optional[ApiListenBrainz] = None
_SHARED_LOCK = threading.Lock()


def get_listenbrainz() -> ApiListenBrainz:
    """Get the shared ListenBrainz client, one rate-limit window for every caller."""
    global _SHARED
    if _SHARED is None:
        with _SHARED_LOCK:
            if _SHARED is None:
                _SHARED = ApiListenBrainz()
    return _SHARED
