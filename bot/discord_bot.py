import discord
import requests
import os
from datetime import datetime

TOKEN = os.getenv("DISCORD_BOT_TOKEN")
API_URL = os.getenv("API_URL", "https://your-fastapi.onrender.com")

intents = discord.Intents.default()
bot = discord.Bot(intents=intents)

# 🧠 Strategic Advice
@bot.slash_command(name="advice", description="Get strategic advice for today")
async def advice(ctx, context: str = None):
    params = {"user_id": 1}  # TODO: map ctx.author.id -> user_id in DB
    if context:
        params["context"] = context
    resp = requests.get(f"{API_URL}/advice", params=params).json()
    embed = discord.Embed(title="🧠 Strategic Advice", description=resp["strategy"])
    await ctx.respond(embed=embed)

# ➕ Add Event
@bot.slash_command(name="add", description="Add a new event")
async def add(ctx, title: str, start_time: str, end_time: str = None):
    """
    Example:
    /add title:"Dentist" start_time:"2025-09-07T16:00:00"
    """
    payload = {
        "title": title,
        "start_time": start_time,
        "end_time": end_time
    }
    resp = requests.post(
        f"{API_URL}/event/add",
        params={"user_id": 1},
        json=payload
    )
    data = resp.json()
    if "id" in data:
        await ctx.respond(f"✅ Added event: **{data['title']}** at {data['start_time']}")
    else:
        await ctx.respond(f"⚠️ Error: {data}")

# 🔄 Reschedule Event
@bot.slash_command(name="reschedule", description="Reschedule an event by ID")
async def reschedule(ctx, event_id: int, new_start: str):
    """
    Example:
    /reschedule event_id:3 new_start:"2025-09-07T19:00:00"
    """
    resp = requests.post(
        f"{API_URL}/event/reschedule",
        params={"event_id": event_id, "start_time": new_start}
    )
    data = resp.json()
    if "id" in data:
        await ctx.respond(f"🔄 Rescheduled **{data['title']}** → {data['start_time']}")
    else:
        await ctx.respond(f"⚠️ Error: {data}")

@bot.slash_command(name="list", description="List events (today or this week, filter by status)")
async def list_events(ctx, range: str = "today", status: str = None):
    """
    Example:
    /list range:today
    /list range:week
    /list range:week status:pending
    /list range:today status:completed
    """
    params = {"user_id": 1, "range": range}
    if status:
        params["status"] = status
    resp = requests.get(f"{API_URL}/events/list", params=params).json()

    if not resp:
        await ctx.respond(f"📭 No events found for {range} {status or ''}.")
        return

    # Format nicely
    embed = discord.Embed(
        title=f"📅 Events - {range.capitalize()} ({status or 'all'})",
        color=discord.Color.blue()
    )

    for e in resp:
        embed.add_field(
            name=f"[{e['id']}] {e['title']}",
            value=f"🕒 {e['start_time']} | Status: {e['status']}",
            inline=False
        )

    await ctx.respond(embed=embed)
    
# ✅ Mark event as done
@bot.slash_command(name="done", description="Mark an event as completed")
async def done(ctx, event_id: int):
    """
    Example:
    /done event_id:3
    """
    resp = requests.post(f"{API_URL}/event/complete", params={"event_id": event_id}).json()
    if "id" in resp:
        await ctx.respond(f"✅ Marked **{resp['title']}** as completed.")
    else:
        await ctx.respond(f"⚠️ Error: {resp.get('error', 'Unknown error')}")

bot.run(TOKEN)
