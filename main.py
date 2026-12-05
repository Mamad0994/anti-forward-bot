
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)

async def delete_forwarded(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.channel_post

    if message is None:
        return

    if message.forward_origin is not None:
        try:
            await message.delete()
            logging.info("Forwarded message deleted")
        except Exception as e:
            logging.error("Delete failed: %s", e)

def main():
    token = os.environ.get("BOT_TOKEN")

    if not token:
        raise ValueError("BOT_TOKEN is missing")

    app = Application.builder().token(token).build()

    app.add_handler(
        MessageHandler(
            filters.UpdateType.CHANNEL_POST,
            delete_forwarded
        )
    )

    app.run_polling()

if __name__ == "__main__":
    main()
