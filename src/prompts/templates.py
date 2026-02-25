"""
Prompt template loader.

All prompt text lives in prompts.toml at the project root.
This module loads that file and exposes each template as a module-level constant.

Usage with plain Python:
    from prompts.templates import TRAINER_ANALYSIS
    prompt = TRAINER_ANALYSIS.format(athlete_name="Tim", goal="sub-3h marathon", days=7, ...)

Usage with LangChain:
    from langchain.prompts import PromptTemplate
    from prompts.templates import TRAINER_ANALYSIS
    p = PromptTemplate.from_template(TRAINER_ANALYSIS)
    p.format(athlete_name="Tim", ...)
"""

import tomllib
from pathlib import Path

_PROMPTS_PATH = Path(__file__).parent.parent.parent / "prompts.toml"


def _load() -> dict:
    with open(_PROMPTS_PATH, "rb") as f:
        return tomllib.load(f)


_data = _load()

# System prompts (no slots — used as-is for LLM system role)
TRAINING_AGENT: str = _data["system"]["training_agent"]
FITNESS_COACH: str = _data["system"]["fitness_coach"]
RESEARCH_ASSISTANT: str = _data["system"]["research_assistant"]

# User-facing prompt templates with {slot} placeholders
ACTIVITY_SUMMARY: str = _data["prompts"]["activity_summary"]
TRAINER_ANALYSIS: str = _data["prompts"]["trainer_analysis"]
INFLUENCER_INSIGHTS: str = _data["prompts"]["influencer_insights"]
WEEKLY_PLAN: str = _data["prompts"]["weekly_plan"]
