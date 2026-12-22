
import os
import asyncio
from telegram import Update, ChatPermissions
from telegram.ext import Application, MessageHandler, ContextTypes, filters

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@effotbalmarket"

async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat

    try:
        member = await context.bot.get_chat_member(CHANNEL, user.id)
        if member.status in ["member", "administrator", "creator"]:
            return

        await context.bot.restrict_chat_member(
            chat.id, user.id,
            ChatPermissions(can_send_messages=False)
        )
        await update.message.reply_text(
            "Барои навиштан аввал ба канал обуна шав: https://t.me/effotbalmarket"
        )
    except Exception:
        await update.message.reply_text("Санҷиши обуна нашуд. Ба админ муроҷиат кун.")

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, check))
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
