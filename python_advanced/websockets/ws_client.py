#!/usr/bin/env python3
"""
Minimal asynchronous WebSocket client.
"""
import asyncio
import websockets


async def connect_and_send(uri: str, text: str) -> str:
    """Open a connection, send one message, receive one reply, and close."""
    async with websockets.connect(uri) as websocket:
        await websocket.send(text)
        response = await websocket.recv()
        if isinstance(response, bytes):
            return response.decode("utf-8")
        return response


async def main():
    """Connect to the local echo server, send 'Hello WebSocket', and print."""
    response = await connect_and_send(
        "ws://127.0.0.1:8765", "Hello WebSocket"
    )
    print(response, end="")


if __name__ == "__main__":
    asyncio.run(main())
