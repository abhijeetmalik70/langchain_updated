
"""Run the same Groq chat agent used by the notebook."""

import argparse
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq


def get_weather(city: str) -> str:
    """Explain whether current weather data is available for a city."""
    return (
        f"Live weather data for {city} is unavailable: this demo tool is not "
        "connected to a weather service. Do not invent weather conditions."
    )


def build_agent():
    load_dotenv(Path(__file__).with_name(".env"))
    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("Set GROQ_API_KEY in the project's .env file.")
    return create_agent(
        model=ChatGroq(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
            temperature=0,
            timeout=30,
            max_retries=2,
        ),
        system_prompt=(
            "You are a helpful assistant. Use get_weather for current weather "
            "questions. Clearly explain when live data is unavailable."
        ),
        tools=[get_weather],
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", nargs="?", default="Say hello in one sentence.")
    args = parser.parse_args()
    result = build_agent().invoke(
        {"messages": [{"role": "user", "content": args.prompt}]}
    )
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
