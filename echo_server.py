import asyncio
from websockets.asyncio.server import serve


async def echo(websocket):
    print("Client connected")

    try:
        async for message in websocket:
            print(f"Received: {message}")
            await websocket.send(message)
    finally:
        print("Client disconnected")


async def main():
    async with serve(echo, "127.0.0.1", 8765):
        print("Echo server started on port 8765")
        await asyncio.Future()


asyncio.run(main())
