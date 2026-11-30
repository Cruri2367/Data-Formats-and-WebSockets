import asyncio
from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosed

clients = set()


async def broadcast(message, sender):
    for client in list(clients):
        if client != sender:
            try:
                await client.send(message)
            except ConnectionClosed:
                clients.discard(client)


async def chat(websocket):
    clients.add(websocket)
    name = "Unknown"

    try:
        name = await websocket.recv()

        print(f"{name} connected")
        await broadcast(
            f"{name} joined the chat", websocket
        )

        async for message in websocket:
            text = f"{name}: {message}"
            print(text)

            await broadcast(text, websocket)

    except ConnectionClosed:
        pass

    finally:
        clients.discard(websocket)

        print(f"{name} disconnected")
        print(f"Close code: {websocket.close_code}")

        await broadcast(
            f"{name} left the chat", websocket
        )


async def main():
    async with serve(
        chat,
        "127.0.0.1",
        8766,
        ping_interval=20,
        ping_timeout=20,
        max_size=65536
    ):
        print("Chat server started on port 8766")
        await asyncio.Future()


asyncio.run(main())
