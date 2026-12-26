from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from app.telegram_client import client
from app.websocket import manager


@asynccontextmanager
async def lifespan(app: FastAPI):
    # ===code initializating while SERVER STARTING===
    print("Запуск клиента Telethon...")
    await client.start()
    print("Telethon успешно подключён!")

    yield  #<---- main server working algorithm

    #===SERVER STOP code===
    print("Отключение клиента Telethon...")
    await client.disconnect()


app = FastAPI(title="Universal Messenger API", lifespan=lifespan)

#frontend to backend applying...
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # На этапе разработки разрешены любые порты
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def health_check():
    return {"status": "ok", "telegram_connected": client.is_connected()}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            #Hilding sockets opened on and waiting for your messages :3
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)
