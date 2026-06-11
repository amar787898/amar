import os
import asyncio
from pyrogram import Client, filters
from pytgcalls import PyTgCalls, idle
from pytgcalls.types.input_stream import AudioPiped
import yt_dlp

# جلب البيانات من متغيرات البيئة (أكثر أماناً على Render)
API_ID = int(os.environ.get("API_ID", "30825109"))
API_HASH = os.environ.get("API_HASH", "fdd1985f4860310f2c074346f9ac032e")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8870535485:AAGP5pUqoLPtB6nURH6m1SRMOtGxsb0tGRM")

app = Client("music_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)
call_py = PyTgCalls(app)

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_text("البوت يعمل بنجاح على Render! أرسل /play [رابط يوتيوب]")

@app.on_message(filters.command("play"))
async def play(client, message):
    if len(message.command) < 2: return
    query = message.command[1]
    chat_id = message.chat.id
    m = await message.reply_text("جاري التحميل...")
    
    try:
        if not os.path.exists("downloads"): os.makedirs("downloads")
        ydl_opts = {'format': 'bestaudio/best', 'outtmpl': 'downloads/%(id)s.%(ext)s', 'quiet': True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(query, download=True)
            file_path = ydl.prepare_filename(info)
        
        await call_py.join_group_call(chat_id, AudioPiped(file_path))
        await m.edit(f"جاري تشغيل: {info['title']}")
    except Exception as e:
        await m.edit(f"خطأ: {e}")

@app.on_message(filters.command("stop"))
async def stop(client, message):
    try:
        await call_py.leave_group_call(message.chat.id)
        await message.reply_text("تم الإيقاف.")
    except: pass

async def main():
    await app.start()
    await call_py.start()
    print("البوت يعمل!")
    await idle()

if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(main())
