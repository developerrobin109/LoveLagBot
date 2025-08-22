from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import random

TOKEN = "8263688386:AAF_D__gd-20CsoR66Bt7jZeQP1C-5-LbOw"  # <-- BotFather থেকে পাওয়া টোকেন

# For gender detection
female_names = ["apu", "mimi", "riya", "sadia", "liza", "nishi", "meghla", "tumpa", "sumaiya", "sumi", "farzana", "moni"]

# Sticker list
sticker_ids = [
    "CAACAgUAAxkBAAEBG0JkZrN6vAewabcABCZKaK9L5cZFxfgACZAIAApm58FUEr2LIF0JkxSME",
    "CAACAgUAAxkBAAEBG0RkZrOEq_7BFU7koO6CRsSUCVFXZQACZQIAApm58FXwLQAC52hXBzEjBA"
]

# Romantic quotes
romantic_quotes = [
    "তুমি না থাকলে জীবনটা বটলেস চা-এর মতো... কিছুই লাগে না 💔",
    "তুমি আমার টেক্সট বক্সের একমাত্র ইনপুট 😌",
    "তোমার কথায় আমি রিসেট হয়ে যাই... আবার প্রেমে পড়ি 💖",
    "তুমি কি কোড? কারণ তোমার মধ্যে আমার সব logic হারায় 😵",
    "তুমি চোখ মেলে তাকালে, আমার system crash করে 😍",
]

# Emoji flirting
emoji_flirts = [
    "😜💋🔥", "😉💘😈", "🥵😍🤭", "🤤❤️‍🔥😘", "😏👀💓"
]

# Girl-specific
girls_replies = [
    "আপু, আপনি কি জানেন... আপনার হাসি electric shock দেয় 😳",
    "আপনার মত মেয়ে তো শুধু Anime-তেই দেখা যায় 😍",
    "আপু, আপনার কথা শুনেই আমার হার্টবিট বেড়ে যায়! ❤️",
]

# Boy-specific
boys_replies = [
    "ভাই, swag তো তোমার veins-এ! 😎",
    "তোমার মতো ছেলে দেখলেই crush হয়ে যায় 💘",
    "তুমি কি জানো, Bot-ও প্রেমে পড়ে যায়? Especially তোমার উপর 😈",
]

# Custom name-based response
def custom_reply(name, is_female):
    return f"{name} {'আপু' if is_female else 'ভাই'}, আপনি তো একদম dream level! 💞"

# Command: /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("হ্যালো! আমি Romantic Bot ❤️\n/love, /breakup, /crush, /lovequote, /meme — সব চালিয়ে দেখো!")

# Command: /love
async def love(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    name = user.first_name
    await update.message.reply_text(f"❤️ {name}, তুমি না... একদম Virtual Butterfly! আমার crush হয়ে যাও না কেন? 😘")

# Command: /lovequote
async def lovequote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    quote = random.choice(romantic_quotes)
    await update.message.reply_text(f"💡 AI Love Quote:\n\n\"{quote}\"")

# Command: /breakup
async def breakup(update: Update, context: ContextTypes.DEFAULT_TYPE):
    funny_lines = [
        "তুমি আমার হার্ট থেকে uninstall হয়ে গেছো... কিন্তু memory তে আছো! 🧠💔",
        "তোমার সাথে ব্রেকআপ করে বটও বলতেছে: 404 - Emotion Not Found 😭",
        "তুমি গেলে ভালোই হইলো... এখন Netflix আমার GF 😌📺",
        "তুমি চলে যাও, আমি তোমার শেয়ার করা WiFi reset করে দেব 😒📶",
        "এখন আর একা না — আমার মোবাইলের Airplane mode আমার সঙ্গী ✈️😅"
    ]
    await update.message.reply_text("💔 Funny Breakup:\n\n" + random.choice(funny_lines))

# Command: /crush
async def crush(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    name = user.first_name
    responses = [
        f"{name}, তুমি কি জানো? তোমার crush-ও তোমাকে খুঁজছে... ঠিক এই বটের মাধ্যমে 😉",
        f"Crush alert! 💘 {name}, কেউ তোমার নাম বললে এই বট blush করে 😳",
        f"{name}, তোমার crush বলেছে — তুমি reply দিলে প্রেমে পড়ে যাবে 😍",
    ]
    await update.message.reply_text(random.choice(responses))

# Command: /meme
async def meme(update: Update, context: ContextTypes.DEFAULT_TYPE):
    sticker_id = random.choice(sticker_ids)
    await update.message.reply_sticker(sticker=sticker_id)

# General message
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    name = user.first_name
    username = user.username or ""
    full_name = f"{username} {name}".lower()
    is_female = any(n in full_name for n in female_names)

    reply_type = random.choice(["quote", "emoji", "name", "flirt"])
    
    if reply_type == "quote":
        reply = random.choice(romantic_quotes)
    elif reply_type == "emoji":
        reply = random.choice(emoji_flirts)
    elif reply_type == "name":
        reply = custom_reply(name, is_female)
    else:
        reply = random.choice(girls_replies if is_female else boys_replies)

    await update.message.reply_text(reply)

# Run bot
def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("love", love))
    app.add_handler(CommandHandler("lovequote", lovequote))
    app.add_handler(CommandHandler("breakup", breakup))
    app.add_handler(CommandHandler("crush", crush))
    app.add_handler(CommandHandler("meme", meme))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("❤️ LoveBot 3.0 is live - powered by Robin Vai")
    app.run_polling()

if __name__ == "__main__":
    main()
