"""
Centralized prompt templates using LangChain-compatible {slot} syntax.

All LLM prompts live here — never inline them in tool or handler code.

Usage with plain Python:
    from worldbreaker.prompts.templates import TRAINER_ANALYSIS
    prompt = TRAINER_ANALYSIS.format(athlete_name="Tim", goal="sub-3h marathon", ...)

Usage with LangChain:
    from langchain.prompts import PromptTemplate
    from worldbreaker.prompts.templates import TRAINER_ANALYSIS
    p = PromptTemplate.from_template(TRAINER_ANALYSIS)
    p.format(athlete_name="Tim", ...)
"""

ACTIVITY_SUMMARY = """\
You are a fitness coach specializing in running and powerlifting.

Athlete: {athlete_name}
Period: last {days} days

Recent training activities:
{activity_list}

Summarize the training load and highlight any notable trends in volume,
intensity, or recovery.
"""

TRAINER_ANALYSIS = """\
You are an elite coach helping maximize both strength and running performance.

Athlete profile:
- Name: {athlete_name}
- Goal: {goal}

Recent activity data (last {days} days):
{activity_list}

Provide a detailed analysis covering:
1. Training load balance between strength and endurance
2. Recovery indicators (heart rate trends, rest days)
3. Specific recommendations to improve {goal}
4. Any red flags or overtraining signals
"""

INFLUENCER_INSIGHTS = """\
You are a fitness research assistant.

Below are recent videos and transcripts from influential coaches and athletes
in strength and running:

{video_summaries}

Extract and summarize:
1. Key training methodologies mentioned
2. Specific exercises or protocols recommended
3. Nutrition or recovery advice
4. Anything relevant to powerlifting and running performance
"""

WEEKLY_PLAN = """\
You are an expert periodization coach for combined strength and running athletes.

Athlete: {athlete_name}
Primary goal: {primary_goal}
Secondary goal: {secondary_goal}
Current weekly volume: {current_volume}
Available training days: {training_days}

Design a 7-day training plan that balances both disciplines without
compromising recovery. Include sets, reps, paces, and RPE targets where
relevant.
"""
