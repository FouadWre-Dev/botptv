import asyncio
import re

async def extract_number(text: str):
    numbers = re.findall(r"\d+", text)
    return " ".join(numbers) if numbers else None


async def process_text2(text: str, progress_callback=None):

    for i in range(1, 3):

        await asyncio.sleep(0.5)

        if progress_callback:
            await progress_callback(i)

    result = await extract_number(text)
    return result






async def process_text(text: str, progress_callback=None):
    pass
    
    
