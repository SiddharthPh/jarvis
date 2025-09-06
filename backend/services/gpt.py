from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_strategy(events, context_message=None):
    event_list = "\n".join([f"- {e.title} at {e.start_time}" for e in events])
    prompt = f"""
    You are a personal AI manager. 
    The user feels overwhelmed and is asking for strategy.
    Here are today's events:
    {event_list}

    Context from user: {context_message}

    Give the BEST strategy to:
    - Prioritize what matters most
    - Drop or reschedule what is less urgent
    - Suggest quick wins and energy management
    Format clearly with bullets and short explanations.
    """

    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.choices[0].message["content"]
