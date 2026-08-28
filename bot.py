import os
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot ishladi!")

def run_http_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
    server.serve_forever()

threading.Thread(target=run_http_server, daemon=True).start()
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp

TOKEN = "8970707143:AAHsUPRnxKNbwGF10xbE6Y0V7h9JnycbHo8"

# /start bosilganda
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! 👋\n"
        "Men Instagram Downloader botman.\n\n"
        "Menga Instagram Post yoki Reels linkini yuboring!"
    )

# Link kelganda uni yuklab yuborish
async def download_instagram_media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    
    if "instagram.com" not in url:
        await update.message.reply_text("Iltimos, faqat to‘g‘ri Instagram linkini yuboring! ❌")
        return

    msg = await update.message.reply_text("Ajoyib! Kontent yuklanmoqda, kuting... ⏳")

    ydl_opts = {
        'format': 'best',
        'outtmpl': 'downloads/%(id)s.%(ext)s',
        'quiet': True,
        'no_warnings': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        with open(filename, 'rb') as video:
            await update.message.reply_video(
                video=video,
                caption="Siz so‘ragan media tayyor! ✅\n\n@download_media_uz_bot"
            )

        await msg.delete()
        if os.path.exists(filename):
            os.remove(filename)

    except Exception as e:
        await msg.edit_text("Ushbu kontentni yuklab bo‘lmadi. ❌\nProfil yopiq (private) bo‘lishi yoki link xato bo‘lishi mumkin.")
        print(f"Xatolik: {e}")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_instagram_media))

    print("Bot ishga tushdi va linklarni kutmoqda...")
    app.run_polling()

if __name__ == "__main__":
    main()
    
