import feedparser
import schedule
import time
import os
from openai import OpenAI
from telegram import Bot
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
bot = Bot(token=os.getenv("TELEGRAM_TOKEN"))

def summarize(text):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": f"Summarize this AI news: {text}"}]
    )
    return response.choices[0].message.content

def run_agent():
    feed = feedparser.parse("https://news.google.com/rss/search?q=artificial+intelligence")
    
    for entry in feed.entries[:5]:
        summary = summarize(entry.title)
        message = f"📰 {entry.title}\n\n{summary}"
        bot.send_message(chat_id=os.getenv("CHAT_ID"), text=message)

schedule.every().day.at("08:00").do(run_agent)

print("Agent is running...")

while True:
    schedule.run_pending()
    time.sleep(60)