from __future__ import annotations

import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi

from worldbreaker.config import config


def _ydl_opts() -> dict:
    return {"quiet": True, "no_warnings": True, "skip_download": True}


def fetch_channel_videos(
    channel_url: str,
    limit: int | None = None,
    fetch_transcripts: bool | None = None,
) -> list[dict]:
    """
    Return recent videos from a YouTube channel URL.

    Args:
        channel_url: e.g. "https://www.youtube.com/@PanaSauce/videos"
        limit: how many recent videos (defaults to config value)
        fetch_transcripts: whether to pull full transcripts (defaults to config value)
    """
    cfg = config["youtube"]
    limit = limit if limit is not None else cfg.get("max_videos", 5)
    fetch_transcripts = (
        fetch_transcripts
        if fetch_transcripts is not None
        else cfg.get("fetch_transcripts", False)
    )

    results = []

    with yt_dlp.YoutubeDL(_ydl_opts()) as ydl:
        info = ydl.extract_info(channel_url, download=False)
        videos = (info.get("entries") or [])[:limit]

        for video in videos:
            video_id = video.get("id")
            entry = {
                "video_id": video_id,
                "title": video.get("title"),
                "upload_date": video.get("upload_date"),  # YYYYMMDD
                "url": video.get("webpage_url"),
                "channel": video.get("uploader"),
                "transcript": None,
            }

            if fetch_transcripts and video_id:
                try:
                    chunks = YouTubeTranscriptApi.get_transcript(video_id)
                    entry["transcript"] = " ".join(c["text"] for c in chunks)
                except Exception:
                    pass  # transcript unavailable; field stays None

            results.append(entry)

    return results


def fetch_all_influencer_videos() -> list[dict]:
    """Fetch videos from all channels listed in config.toml [youtube]."""
    channels = config["youtube"].get("channels", [])
    all_videos = []
    for channel_url in channels:
        all_videos.extend(fetch_channel_videos(channel_url))
    return all_videos
