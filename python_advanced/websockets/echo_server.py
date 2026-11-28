#!/usr/bin/env python3
"""
Minimal asynchronous WebSocket echo server.
"""
import asyncio
import websockets


async def connection_handler(websocket):
    """Echo back every incoming text message on a persistent connection."""
    async for message in websocket:
        if isinstance(message, str):
            await websocket.send(message)


async def main():
    """Start the WebSocket server bound to IPv4 127.0.0.1 on port 8765."""
    async with websockets.serve(connection_handler, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
