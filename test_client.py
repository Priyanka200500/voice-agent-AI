import asyncio
import websockets


async def run():
    url = "ws://localhost:8000/ws"

    async with websockets.connect(url) as websocket:
        print("Connected to server")

        # Tell server we are ready
        await websocket.send("READY")

        while True:
            message = await websocket.recv()

            # If server sends binary (audio)
            if isinstance(message, bytes):
                print(f"Audio chunk received: {len(message)} bytes")

            else:
                print("SERVER:", message)

                # When live mode starts, send fake audio
                if message == "SYSTEM: PHASE_2_LIVE_START":
                    print("\n--- Sending mock audio to simulate user speech ---\n")
                    await websocket.send(b"\x00" * 2048)


asyncio.run(run())