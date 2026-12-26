from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        # this is list of active connections from frontend
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)


    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        #sending a "word-data" in JSON to the all opened interfaces
        for connection in self.active_connections:
            await  connection.send_json(message)

#main instance for Not.app
manager = ConnectionManager()