import asyncio
from websockets.asyncio.client import connect


async def main():
    async with connect("ws://127.0.0.1:8765") as ws:
        message = input("Enter message: ")

        await ws.send(message)
        print(f"Sent: {message}")

        response = await ws.recv()
        print(f"Received: {response}")

        await ws.close(code=1000)
        print("Connection closed")


asyncio.run(main())
