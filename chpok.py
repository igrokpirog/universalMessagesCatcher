from telethon import TelegramClient, events
from dotenv import load_dotenv
from winotify import Notification, audio
import os
import asyncio

#os.environ.clear()
load_dotenv(override=True)

TELEGRAM_API_ID = int(os.environ.get("TELEGRAM_API_ID"))
TELEGRAM_API_HASH = os.environ.get("TELEGRAM_API_HASH")

client = TelegramClient("session_name", TELEGRAM_API_ID, TELEGRAM_API_HASH)

@client.on(events.NewMessage(incoming=True))
async def handle_new_message(event):

    if not event.is_private:
        return

    sender = await event.get_sender()
    sender_name = getattr(sender, "first_name", "Unkown")
    message_text = event.raw_text or "Mediafile"

    print(f"New message from {sender_name}: {message_text}")

    toast = Notification(
        app_id="Not.app",
        title=f"Telegram | New message from {sender_name}",
        msg=message_text[:200],
        duration="long"
    )

    toast.set_audio(audio.SMS, loop=False)
    toast.show()


async def main():
    await client.start()
    print("Client is started! Looking for incoming messages...")
    await client.run_until_disconnected()

asyncio.run(main())