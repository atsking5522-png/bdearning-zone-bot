import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = 0  # pore tomar ID bosaba

feedbacks = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💰 Balance", callback_data="balance")],
        [InlineKeyboardButton("⭐ Payment Proof - Last 30", callback_data="feedback")],
        [InlineKeyboardButton("📸 Feedback Dao", callback_data="upload_feedback")],
        [InlineKeyboardButton("✅ Active Koro - 20 Taka", callback_data="active")],
        [InlineKeyboardButton("👤 Refer & Earn", callback_data="refer")],
    ]
    await update.message.reply_text(
        "👋 Welcome to BD Earning Zone!\n\n"
        "💰 Daily Task kore Taka Income koro\n"
        "✅ Active Fee: 20 Taka\n"
        "⭐ 100% Real Payment\n\n"
        "Niche theke ekta option beche nao:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "balance":
        await query.message.reply_text("💰 Tomar Balance: 0 Taka\n\nTask kore income koro!")
    elif query.data == "feedback":
        if not feedbacks:
            await query.message.reply_text("⭐ Last 30 Payment Proof:\n\nEkhono kono proof nai, tumi prothom hou!")
        else:
            txt = "⭐ Last 30 Payment Proof:\n\n"
            for i, fb in enumerate(feedbacks[-30:], 1):
                txt += f"{i}. {fb} ✅\n"
            await query.message.reply_text(txt)
    elif query.data == "active":
        await query.message.reply_text("✅ Active Korte:\n\n1. bKash/Nagad e 20 Taka Send Money koro\nNumber: 01XXXXXXXXX\n2. TrxID ekhane pathao\nAdmin approve korlei Active!")
    elif query.data == "upload_feedback":
        await query.message.reply_text("📸 Tomar bKash Screenshot ekhane pathao, Admin approve korle Feedback List e add hobe!")
    elif query.data == "refer":
        await query.message.reply_text("👤 Refer & Earn:\n\nTomar Link: https://t.me/bdearning_zone_bot?start=ref\n\nProti Refer e 5 Taka!")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
