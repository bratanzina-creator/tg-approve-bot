import os
from telegram import Update
from telegram.ext import ApplicationBuilder, ChatJoinRequestHandler, ContextTypes

TOKEN = os.getenv("8163232055:AAFxabgeVCAly503cundy_oO6hvPg4YXEkY")

async def approve(update: Update, context: ContextTypes.DEFAULT_TYPE):
    req = update.chat_join_request
    await context.bot.approve_chat_join_request(
        chat_id=req.chat.id,
        user_id=req.from_user.id
    )

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(ChatJoinRequestHandler(approve))
    app.run_polling()

if __name__ == "__main__":
    main()
