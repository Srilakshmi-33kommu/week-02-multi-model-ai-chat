"""Async streaming simulation and safe stream collection."""
import asyncio

async def simulated_stream(chunks=("Hello", " from", " AI")):
    for chunk in chunks:
        await asyncio.sleep(0)
        yield chunk

async def collect_stream(chunks=("Hello", " from", " AI"), interrupt_after=None):
    collected = []
    try:
        async for index, chunk in enumerate_stream(chunks):
            if interrupt_after is not None and index >= interrupt_after:
                raise InterruptedError("Stream interrupted by test.")
            collected.append(chunk)
    except InterruptedError:
        return {"text": "".join(collected), "interrupted": True}
    return {"text": "".join(collected), "interrupted": False}

async def enumerate_stream(chunks):
    index = 0
    async for chunk in simulated_stream(chunks):
        yield index, chunk
        index += 1
