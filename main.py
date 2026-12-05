import os
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

async def delete_forward(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.channel_post

    if message and message.forward_origin:
        await message.delete()

app = Application.builder().token(
    os.environ["BOT_TOKEN"]
).build()

app.add_handler(
    MessageHandler(filters.UpdateType.CHANNEL_POST, delete_forward)
)

app.run_polling()