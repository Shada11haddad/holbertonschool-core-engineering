#!/usr/bin/env python3
"""
Asynchronous WebSocket broadcast server distributing messages to all clients.
"""
import asyncio
import websockets
from websockets.exceptions import ConnectionClosed

connected_clients = set()


async def broadcast(message: str):
    """Send a formatted broadcast message to all active clients."""
    if not connected_clients:
        return
    payload = f"B:{message}"
    await asyncio.gather(
        *(client.send(payload) for client in list(connected_clients)),
        return_exceptions=True,
    )


async def connection_handler(websocket):
    """Register a client, broadcast its messages, and clean up on exit."""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            if isinstance(message, str):
                await broadcast(message)
    except ConnectionClosed:
        pass
    finally:
        connected_clients.discard(websocket)


async def main():
    """Start the broadcast WebSocket server on 127.0.0.1:8765."""
    async with websockets.serve(connection_handler, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
