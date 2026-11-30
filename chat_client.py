import asyncio
from websockets.asyncio.client import connect
from websockets.exceptions import ConnectionClosed


async def receive(ws):
    try:
        async for message in ws:
            print(f"\n{message}")
    except ConnectionClosed:
        pass


async def send(ws):
    while True:
        message = await asyncio.to_thread(input, "> ")

        if message == "/exit":
            await ws.close(
                code=1000,
                reason="User exit"
            )
            break

        if message == "/ping":
            pong = await ws.ping()
            latency = await asyncio.wait_for(
                pong, timeout=5
            )
            print(f"PONG received: {latency * 1000:.2f} ms")
            continue

        await ws.send(message)


async def main():
    name = input("Enter your name: ")

    async with connect(
        "ws://127.0.0.1:8766"
    ) as ws:

        await ws.send(name)

        print("Connected to chat")
        print("/ping - check connection")
        print("/exit - close connection")

        receiver = asyncio.create_task(receive(ws))

        try:
            await send(ws)
        finally:
            receiver.cancel()

            await asyncio.gather(
                receiver,
                return_exceptions=True
            )

        print(f"Connection closed: {ws.close_code}")


asyncio.run(main())
