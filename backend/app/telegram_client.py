from telethon import TelegramClient, events
from app.config import API_ID, API_HASH, SESSION_PATH
from app.websocket import manager

#initializating absolute data path
client = TelegramClient(SESSION_PATH, API_ID, API_HASH)


@client.on(events.NewMessage(incoming=True))
async def handle_new_message(event):
    #filtering only direct messages
    if not event.is_private:
        return

    #
    sender = await event.get_sender()
    sender_name = getattr(sender, "first_name", "") or getattr(sender, "title", "Неизвестный")

    #packaging data structure for sending....
    payload = {
        "type": "new_message",
        "source": "telegram",
        "chat_id": event.chat_id,
        "sender_name": sender_name,
        "text": event.raw_text,
        "date": event.date.isoformat(),
    }

    print(f"[TG] Новое сообщение от {sender_name}: | {event.raw_text}")
    #sending to frontend through websocket
    await manager.broadcast(payload)
