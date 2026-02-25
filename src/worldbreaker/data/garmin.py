from __future__ import annotations

from datetime import date

from garminconnect import Garmin, GarminConnectAuthenticationError

from worldbreaker.config import config


def _client() -> Garmin:
    cfg = config["garmin"]
    return Garmin(email=cfg["email"], password=cfg["password"])


def fetch_activities(start: date, end: date) -> list[dict]:
    """Authenticate and return activities between start and end dates."""
    client = _client()
    try:
        client.login()
    except GarminConnectAuthenticationError as exc:
        raise RuntimeError(
            "Garmin authentication failed — check config.toml [garmin]"
        ) from exc

    return client.get_activities_by_date(start.isoformat(), end.isoformat())
