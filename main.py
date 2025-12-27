import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# 🔐 PUT YOUR REAL BOT TOKEN BELOW
BOT_TOKEN = "5002701442:AAGkhDkgNhktlbdk45yAa6AbV-C4ZfkuchU"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# ▶️ START COMMAND
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to Kanapro AI\n\n"
        "Send match details in this format:\n\n"
        "Team A vs Team B\n"
        "Odds:\n"
        "Date:\n"
        "Competition:\n\n"
        "Type NEXT when you want to send a new match."
    )

# ▶️ HANDLE ALL TEXT MESSAGES
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip().lower()

    if text == "next":
        await update.message.reply_text(
            "✅ Ready for next match.\n\n"
            "Please send:\n"
            "Team A vs Team B\n"
            "Odds:\n"
            "Date:\n"
            "Competition:"
        )
    else:
        await update.message.reply_text(
            "📥 Match received.\n\n"
            "⏳ Analysis will be added soon.\n\n"
            "Type NEXT to reset."
        )

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Kanapro AI Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
