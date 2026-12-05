import os
import subprocess
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hi bn! Video ekak ewanna, mama eka 4K karala dennam")

async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    await msg.reply_text("Video eka labuna! 4K karanawa... tikak inna bn")

    file = await msg.video.get_file() if msg.video else await msg.document.get_file()
    input_path = "input.mp4"
    output_path = "output_4k.mp4"
    await file.download_to_drive(input_path)

    cmd = ["ffmpeg", "-y", "-i", input_path, "-vf", "scale=3840:2160:flags=lanczos", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "copy", output_path]
    subprocess.run(cmd)

    await msg.reply_video(video=open(output_path, 'rb'), caption="4K iwarai bn!")
    os.remove(input_path)
    os.remove(output_path)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.VIDEO | filters.Document.VIDEO, handle_video))
print("Bot on!")
app.run_polling()
