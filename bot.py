from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8946483220:AAHhmR9UUuSfw9UNo1yDmQrReRJSKh0Uz8k"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام 🎵\nبات آماده است!"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.run_polling()
