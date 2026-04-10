import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# ── CONFIG ──
BOT_TOKEN  = os.environ.get("BOT_TOKEN")
APP_URL    = "https://tapbot.edgeone.app/"
ADMIN_ID   = 7444959075

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# ── /start COMMAND ──
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user       = update.effective_user
    first_name = user.first_name or "Tapper"
    ref_code   = f"REF{user.id}"

    # Check if referred by someone
    referred_by = None
    if context.args:
        referred_by = context.args[0]

    # Notcoin-style welcome message
    message = (
        f"👋 Welcome, *{first_name}*!\n\n"
        f"🪙 *ClickValute — Tap & Earn CVT*\n\n"
        f"Tap coins, complete challenges,\n"
        f"invite friends & multiply your earnings!\n\n"
        f"💎 *Your rewards are waiting:*\n"
        f"• Tap to earn CVT tokens daily\n"
        f"• 🔥 Streak bonuses every day\n"
        f"• 👥 Invite friends → 10% forever\n"
        f"• ⚡ Buy upgrades → earn faster\n"
        f"• 🏆 Top tappers win the leaderboard\n\n"
        f"🚀 *Listing coming soon. Early tappers win big.*\n\n"
        f"Your referral code: `{ref_code}`"
    )

    # Inline keyboard — Notcoin style
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "🚀 Start Tapping",
                web_app={"url": f"{APP_URL}?ref={ref_code}"}
            )
        ],
        [
            InlineKeyboardButton("👥 Invite Friends", switch_inline_query=f"Join me on ClickValute! 🪙\nhttps://t.me/Clickvalutebot?start={ref_code}"),
            InlineKeyboardButton("🏆 Leaderboard", callback_data="leaderboard")
        ],
        [
            InlineKeyboardButton("📢 Channel", url="https://t.me/Clickvalute"),
        ]
    ])

    await update.message.reply_photo(
        photo="https://tapbot.edgeone.app/logo.png",
        caption=message,
        parse_mode="Markdown",
        reply_markup=keyboard
    )

    # Notify admin if new user came via referral
    if referred_by:
        try:
            await context.bot.send_message(
                chat_id=ADMIN_ID,
                text=(
                    f"🔗 *New Referral!*\n\n"
                    f"👤 New User: {first_name} (`{user.id}`)\n"
                    f"📎 Referred by code: `{referred_by}`"
                ),
                parse_mode="Markdown"
            )
        except Exception:
            pass

# ── /help COMMAND ──
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🪙 *ClickValute Help*\n\n"
        "/start — Open the app\n"
        "/balance — Check your CVT balance\n"
        "/referral — Get your referral link\n"
        "/help — Show this message",
        parse_mode="Markdown"
    )

# ── /balance COMMAND ──
async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    keyboard = InlineKeyboardMarkup([[
        InlineKeyboardButton("💎 Open Wallet", web_app={"url": APP_URL})
    ]])
    await update.message.reply_text(
        f"💎 *{user.first_name}'s Wallet*\n\n"
        f"Open the app to see your full CVT balance,\n"
        f"upgrades, and listing progress!\n\n"
        f"🚀 Keep tapping to earn more!",
        parse_mode="Markdown",
        reply_markup=keyboard
    )

# ── /referral COMMAND ──
async def referral(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user     = update.effective_user
    ref_code = f"REF{user.id}"
    ref_link = f"https://t.me/Clickvalutebot?start={ref_code}"
    await update.message.reply_text(
        f"👥 *Your Referral Link*\n\n"
        f"`{ref_link}`\n\n"
        f"Share this link and earn *10% of every\n"
        f"friend's earnings forever!* 💰",
        parse_mode="Markdown"
    )

# ── MAIN ──
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start",    start))
    app.add_handler(CommandHandler("help",     help_cmd))
    app.add_handler(CommandHandler("balance",  balance))
    app.add_handler(CommandHandler("referral", referral))
    print("✅ ClickValute Bot is running...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
