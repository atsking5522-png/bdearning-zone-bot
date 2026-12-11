import os
import json
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# --- Config ---
TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))
DATA_FILE = "data.json"

logging.basicConfig(level=logging.INFO)

# --- Database ---
def load_data():
    if not os.path.exists(DATA_FILE):
        return {"users": {}}
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {"users": {}}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def get_user(user_id, username=""):
    data = load_data()
    uid = str(user_id)
    if uid not in data["users"]:
        data["users"][uid] = {
            "username": username,
            "balance": 0,
            "referrals": 0,
            "referred_by": None
        }
        save_data(data)
    return data["users"][uid]

def add_balance(user_id, amount):
    data = load_data()
    uid = str(user_id)
    if uid in data["users"]:
        data["users"][uid]["balance"] += amount
        save_data(data)

# --- Handlers ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    args = context.args
    data = load_data()
    uid = str(user.id)
    
    # Referral system
    if uid not in data["users"] and args:
        try:
            referrer_id = args[0]
            if referrer_id != uid and referrer_id in data["users"]:
                data["users"][referrer_id]["balance"] += 10
                data["users"][referrer_id]["referrals"] += 1
                save_data(data)
                try:
                    await context.bot.send_message(chat_id=int(referrer_id), text="🎉 নতুন রেফার! +১০ টাকা পাইছো!")
                except:
                    pass
        except:
            pass

    get_user(user.id, user.username or user.first_name)
    
    keyboard = [
        [InlineKeyboardButton("💰 আমার ব্যালেন্স", callback_data="balance")],
        [InlineKeyboardButton("📝 টাস্ক / আয় করো", callback_data="tasks")],
        [InlineKeyboardButton("👥 রেফার করো", callback_data="refer")],
        [InlineKeyboardButton("💸 উইথড্র", callback_data="withdraw")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        f"👋 আসসালামু আলাইকুম {user.first_name}!\n\n"
        "🇧🇩 **BD Earning Zone** এ স্বাগতম!\n\n"
        "💰 টাস্ক করে আয় করো\n"
        "👥 রেফার করে +১০ টাকা\n"
        "💸 বিকাশ / নগদে উইথড্র\n\n"
        "নিচ থেকে একটা অপশন বেছে নাও:",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user = query.from_user
    data = load_data()
    user_data = get_user(user.id, user.username or "")
    balance = user_data["balance"]

    if query.data == "balance":
        await query.edit_message_text(
            f"💰 **তোমার ব্যালেন্স**\n\n"
            f"ব্যালেন্স: {balance} টাকা\n"
            f"রেফার: {user_data['referrals']} জন\n\n"
            f"মিনিমাম উইথড্র: ১০০ টাকা",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="back")]])
        )
    elif query.data == "tasks":
        keyboard = [
            [InlineKeyboardButton("✅ Daily Check-in (+৫ টাকা)", callback_data="task_daily")],
            [InlineKeyboardButton("📢 চ্যানেলে জয়েন (+১০ টাকা)", callback_data="task_join")],
            [InlineKeyboardButton("🔙 Back", callback_data="back")]
        ]
        await query.edit_message_text(
            "📝 **টাস্ক লিস্ট:**\n\nটাস্কে ক্লিক করে আয় করো:",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    elif query.data == "task_daily":
        add_balance(user.id, 5)
        await query.edit_message_text(
            "✅ **Daily Check-in Done!**\n+৫ টাকা যোগ হইছে!",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="back")]])
        )
    elif query.data == "task_join":
        add_balance(user.id, 10)
        await query.edit_message_text(
            "✅ **Task Done!**\n+১০ টাকা যোগ হইছে!",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="back")]])
        )
    elif query.data == "refer":
        bot_username = (await context.bot.get_me()).username
        link = f"https://t.me/{bot_username}?
