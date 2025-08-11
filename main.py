import logging
import openai
import requests
import sqlite3
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

import os
from dotenv import load_dotenv
load_dotenv()

#  API KEYS
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
if not TELEGRAM_TOKEN:
    raise ValueError("Please set the TELEGRAM_TOKEN environment variable.")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

openai.api_key = OPENAI_API_KEY

# Enable logging
logging.basicConfig(level=logging.INFO)

# ----- Database Setup -----
conn = sqlite3.connect("utils/chat_history.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    role TEXT,
    content TEXT,
    timestamp TEXT
)
""")
conn.commit()

# ----- Helper Functions -----
def save_message(user_id, role, content):
    cursor.execute("INSERT INTO history (user_id, role, content, timestamp) VALUES (?, ?, ?, ?)",
                   (user_id, role, content, datetime.now().isoformat()))
    conn.commit()

def get_user_history(user_id):
    cursor.execute("SELECT role, content FROM history WHERE user_id=? ORDER BY id ASC", (user_id,))
    rows = cursor.fetchall()
    return [{"role": role, "content": content} for role, content in rows]

def clear_user_history(user_id):
    cursor.execute("DELETE FROM history WHERE user_id=?", (user_id,))
    conn.commit()

# ----- GPT Chat -----
async def chat_with_gpt(user_id, user_input):
    save_message(user_id, "user", user_input)

    messages = [{"role": "system", "content": "You are a helpful personal assistant."}] + get_user_history(user_id)

    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages
    )

    reply = response.choices[0].message.content.strip()
    save_message(user_id, "assistant", reply)
    return reply

# ----- Commands -----
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "👋 Hi! I’m your Personal Assistant Bot.\n\n"
        "Here’s what I can do for you:\n"
        "⏰ **/time** – Get the current date & time.\n"
        "🌤 **/weather <city>** – Get the weather info for your city.\n"
        "🧮 **/calc <expression>** – Calculate math expressions (e.g., `/calc 25+17*2`).\n"
        "🗑 **/reset** – Clear the current chat history with me.\n\n"
        "💡 Just type the above commands to get started!"
    )
    save_message(update.message.from_user.id, update.message.from_user.username, "/start")
    await update.message.reply_text(welcome_text, parse_mode="Markdown")

async def time_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    await update.message.reply_text(f"⏰ Current time: {now}")

async def weather_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) == 0:
        await update.message.reply_text("Please provide a city name. Example: /weather London")
        return
    
    city = " ".join(context.args)
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    response = requests.get(url).json()
    
    if response.get("cod") != 200:
        await update.message.reply_text("❌ City not found.")
        return
    
    temp = response["main"]["temp"]
    desc = response["weather"][0]["description"]
    await update.message.reply_text(f"🌤 Weather in {city.title()}: {desc}, {temp}°C")

async def calc_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        expr = " ".join(context.args)
        result = eval(expr)
        await update.message.reply_text(f"🧮 Result: {result}")
    except:
        await update.message.reply_text("❌ Invalid expression.")

async def reset_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    clear_user_history(update.effective_user.id)
    await update.message.reply_text("✅ Chat history cleared.")

# ----- Handle text messages -----
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_input = update.message.text
    reply = await chat_with_gpt(user_id, user_input)
    await update.message.reply_text(reply)

# ----- Main Bot -----
def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("time", time_command))
    app.add_handler(CommandHandler("weather", weather_command))
    app.add_handler(CommandHandler("calc", calc_command))
    app.add_handler(CommandHandler("reset", reset_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Personal Assistant Bot with SQLite is running...")
    app.run_polling()

if __name__ == '__main__':
    main()
