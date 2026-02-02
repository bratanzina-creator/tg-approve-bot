import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    ChatJoinRequestHandler,
    ContextTypes,
)

# Render Environment Variable: BOT_TOKEN
TOKEN = os.getenv("BOT_TOKEN")


async def approve(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Auto-approve join requests."""
    req = update.chat_join_request
    await context.bot.approve_chat_join_request(
        chat_id=req.chat.id,
        user_id=req.from_user.id,
    )


def run_bot():
    """Run Telegram bot (polling)."""
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing. Set it in Render Environment Variables.")

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(ChatJoinRequestHandler(approve))
    app.run_polling(drop_pending_updates=True)


# Tiny web server so Render thinks this is a web service
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, format, *args):
        # disable default HTTP logs
        return


def run_web():
    port = int(os.environ.get("PORT", "10000"))
    server = HTTPServer(("", port), Handler)
    server.serve_forever()


if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    run_web()
