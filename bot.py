import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("💰 Earn", callback_data="earn")]]
    await update.message.reply_text("Welcome to BD Earning Zone! 🇧🇩\n\n/start দিয়ে শুরু করুন।", reply_markup=InlineKeyboardMarkup(keyboard))

if __name__ == "__main__":
    token = os.environ.get("BOT_TOKEN")
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()
