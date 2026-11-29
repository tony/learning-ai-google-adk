"""Agent definition for the Google Search agent."""

from __future__ import annotations

from google.adk.agents import Agent
from google.adk.tools.google_search_tool import google_search

root_agent = Agent(
    name="google_search_agent",
    model="gemini-2.5-flash-lite",
    instruction=(
        "Answer questions using Google Search when needed. Always cite sources."
    ),
    description="Professional search assistant with Google Search capabilities.",
    tools=[google_search],
)
