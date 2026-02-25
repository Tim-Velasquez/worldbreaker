from __future__ import annotations

from fastmcp import FastMCP

from worldbreaker.config import config
from worldbreaker.data.db import get_recent_activities, init_db
from worldbreaker.data.youtube import fetch_all_influencer_videos
from worldbreaker.prompts.templates import INFLUENCER_INSIGHTS, TRAINER_ANALYSIS

mcp = FastMCP(config["server"]["name"])

# Ensure DB schema exists on startup
init_db()


@mcp.tool
def get_recent_training(days: int = 7) -> list[dict]:
    """Return the last N days of training activity data from the local SQLite database."""
    return get_recent_activities(days=days)


@mcp.tool
def analyze_training(
    days: int = 7,
    goal: str = "maximize strength and running performance",
) -> str:
    """
    Return a trainer-level analysis prompt populated with the last N days of
    activity data. Pass the result to an LLM to get the full analysis.
    """
    activities = get_recent_activities(days=days)
    activity_list = "\n".join(
        f"- {a['activity_type']} on {a['start_time']}: "
        f"{(a['distance_m'] or 0) / 1000:.2f} km, "
        f"{(a['duration_s'] or 0) / 60:.0f} min, "
        f"avg HR {a['avg_hr'] or 'N/A'}"
        for a in activities
    )
    return TRAINER_ANALYSIS.format(
        athlete_name="Athlete",
        goal=goal,
        days=days,
        activity_list=activity_list or "No activities found.",
    )


@mcp.tool
def get_influencer_insights() -> str:
    """
    Fetch recent videos (and optionally transcripts) from configured YouTube
    fitness influencers and return a populated analysis prompt ready for an LLM.
    """
    videos = fetch_all_influencer_videos()
    video_summaries = "\n\n".join(
        f"**{v['channel']}** — {v['title']} ({v['upload_date']})\n"
        f"URL: {v['url']}\n"
        + (f"Transcript excerpt: {v['transcript'][:500]}..." if v.get("transcript") else "")
        for v in videos
    )
    return INFLUENCER_INSIGHTS.format(
        video_summaries=video_summaries or "No videos fetched.",
    )


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
