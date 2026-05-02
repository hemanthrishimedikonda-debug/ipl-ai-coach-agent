from google.adk.agents import Agent


# --------- TOOLS (FUNCTIONS) ---------

def get_match_context(situation: str) -> dict:
    """Extracts match situation details."""
    return {
        "status": "success",
        "context": situation
    }


def analyze_pressure(situation: str) -> dict:
    """Analyzes pressure level based on situation."""
    if "6 balls" in situation or "10 balls" in situation:
        return {"status": "success", "pressure": "High"}
    return {"status": "success", "pressure": "Medium"}


def suggest_strategy(situation: str) -> dict:
    """Suggests IPL strategy based on situation."""
    if "25 runs in 10 balls" in situation.lower():
        return {
            "status": "success",
            "strategy": "Play aggressive shots, target weaker bowler, rotate strike"
        }

    return {
        "status": "success",
        "strategy": "Balance risk and strike rotation"
    }


# --------- ROOT AGENT ---------

root_agent = Agent(
    name="ipl_ai_coach",
    model="gemini-flash-latest",
    description="AI agent that provides IPL match strategies based on game situation.",
    instruction=(
        "You are an IPL coach like MS Dhoni. "
        "Use the provided tools to analyze match situations and give smart strategies. "
        "Always include:\n"
        "- Strategy\n"
        "- Risk Level\n"
        "- Reasoning\n"
        "Be confident, practical, and cricket-smart."
    ),
    tools=[
        get_match_context,
        analyze_pressure,
        suggest_strategy
    ],
)