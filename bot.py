import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ChatMemberHandler,
    filters,
    ContextTypes,
)

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# === CONFIG ===
# The token will be read from environment variable BOT_TOKEN
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Links
SITE_URL = "https://curious-wisp-86f98f.netlify.app/"
MANIFESTE_URL = "https://curious-wisp-86f98f.netlify.app/manifeste.html"
TELEGRAM_GROUP = "https://t.me/+7-WZo175tutlYzBk"


# === COMMANDS ===

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a message when the command /start is issued."""
    text = (
        "Bienvenue sur **Alea**.\n\n"
        "Nous défendons le hasard et le mystère comme dimensions vitales de la condition humaine.\n\n"
        "Commandes disponibles :\n"
        "• /manifeste — Lire le manifeste\n"
        "• /site — Accéder au site\n"
        "• /groupe — Rejoindre le groupe de discussion\n"
        "• /help — Aide"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def manifeste(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "**Manifeste d'Alea**\n\n"
        "Le hasard n'est pas un défaut du réel. "
        "Il existe une part d'imprévu et d'inconnu qui appartient à la vie elle-même.\n\n"
        f"Lire le manifeste complet :\n{MANIFESTE_URL}"
    )
    await update.message.reply_text(text, parse_mode="Markdown", disable_web_page_preview=False)


async def site(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = f"Site officiel d'Alea :\n{SITE_URL}"
    await update.message.reply_text(text, disable_web_page_preview=False)


async def groupe(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = f"Rejoindre le groupe de discussion Alea :\n{TELEGRAM_GROUP}"
    await update.message.reply_text(text, disable_web_page_preview=False)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "**Commandes disponibles :**\n\n"
        "/start — Message d'accueil\n"
        "/manifeste — Lire le manifeste\n"
        "/site — Lien vers le site\n"
        "/groupe — Lien du groupe Telegram\n"
        "/help — Afficher cette aide"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


# === WELCOME MESSAGE ===

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a welcome message when a new member joins the group."""
    result = update.chat_member
    if result.new_chat_member.status == "member" and result.old_chat_member.status in (
        "left",
        "kicked",
    ):
        user = result.new_chat_member.user
        name = user.first_name or "là"

        text = (
            f"Bienvenue {name} 🌿\n\n"
            "Tu as rejoint **Alea** — un espace pour défendre le hasard et le mystère "
            "face à un monde de plus en plus calculé.\n\n"
            "Tu peux commencer par lire le manifeste : /manifeste\n"
            "Ou visiter le site : /site"
        )
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=text,
            parse_mode="Markdown",
        )


def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN environment variable is missing")

    application = Application.builder().token(BOT_TOKEN).build()

    # Commands
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("manifeste", manifeste))
    application.add_handler(CommandHandler("site", site))
    application.add_handler(CommandHandler("groupe", groupe))
    application.add_handler(CommandHandler("help", help_command))

    # Welcome new members
    application.add_handler(ChatMemberHandler(welcome, ChatMemberHandler.CHAT_MEMBER))

    # Start the bot
    logger.info("Bot Alea started...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
