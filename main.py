import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 Bienvenue sur GPU Hunter !\n\n"
        "Je surveille les bonnes affaires PC.\n\n"
        "Commandes disponibles :\n"
        "/start - Accueil\n"
        "/help - Aide\n"
        "/status - Statut du bot"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎮 GPU Hunter\n"
        "Ton assistant pour trouver des composants PC au meilleur prix !"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ GPU Hunter est en ligne !")

def main():
    if not TOKEN:
        raise RuntimeError("Token Telegram manquant")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))

    app.run_polling()

if __name__ == "__main__":
    main()
