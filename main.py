

import asyncio
import logging
import os

from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters,
)
from utils import process_text





TOKEN = "8434183458:AAHA2-K24-DaMAKhd19hU5y1gbqRIDrXksM" # os.getenv("BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger(__name__)


async def echo_text(update: Update, context: ContextTypes.DEFAULT_TYPE):

    msg = await update.message.reply_text("Processing...")


    result = await process_text(update.message.text)
        

    await msg.edit_text("Success ✅")
    await asyncio.sleep(0.5)

    await msg.edit_text(f"Result:\n{result}")







async def echo_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("تم استلام الصورة")

async def unknown_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("نوع الرسالة غير مدعوم")


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            echo_text
        )
    )

    app.add_handler(
        MessageHandler(
            filters.PHOTO,
            echo_photo
        )
    )

    app.add_handler(
        MessageHandler(
            ~filters.COMMAND,
            unknown_message
        )
    )

    logger.info("Bot started...")

    app.run_polling()


if __name__ == "__main__":
    main()