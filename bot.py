import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ADMIN_IDS = {
    int(x.strip()) for x in os.getenv("ADMIN_IDS", "").split(",")
    if x.strip().isdigit()
}
PRIVATE_GROUP_ID = os.getenv("PRIVATE_GROUP_ID")  # optional; e.g. -1001234567890

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=logging.INFO
)
log = logging.getLogger("success_bot")

WELCOME = (
    "Welcome to SUCCESS BOT!\\n\\n"
    "This bot is an informational trading-analysis assistant. "
    "It does not place trades and does not guarantee results.\\n\\n"
    "Commands:\\n"
    "/help — show commands\\n"
    "/signal — explain signal status\\n"
    "/access — request private-group access"
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(WELCOME)

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(WELCOME)

async def signal_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "Signal status: NO TRADE.\\n\\n"
        "A live signal will only be published after a verified market-data "
        "feed is connected and the strategy has enough data. "
        "SUCCESS BOT does not invent Pocket Option OTC prices or signals."
    )

async def access_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    username = f"@{user.username}" if user.username else "(no username)"
    msg = (
        f"Access request received from {user.full_name} {username} "
        f"(Telegram ID: {user.id}).\\n"
        "An administrator must verify eligibility before granting access."
    )
    admins = ADMIN_IDS
    if admins:
        for admin_id in admins:
            try:
                await context.bot.send_message(admin_id, msg)
            except Exception:
                log.exception("Could not notify admin %s", admin_id)
        await update.effective_message.reply_text(
            "Your request was sent to the administrator for review."
        )
    else:
        await update.effective_message.reply_text(
            "Access requests are not configured yet. Please contact the group administrator."
        )

async def status_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "SUCCESS BOT is online.\\n"
        "Market-data feed: NOT CONNECTED\\n"
        "Automatic signals: DISABLED until a reliable feed is configured."
    )

def main():
    if not TOKEN:
        raise RuntimeError("Set TELEGRAM_BOT_TOKEN as an environment secret.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("signal", signal_cmd))
    app.add_handler(CommandHandler("access", access_cmd))
    app.add_handler(CommandHandler("status", status_cmd))
    log.info("SUCCESS BOT starting")
    app.run_polling()

if __name__ == "__main__":
    main()
