"""File utility functions."""

import asyncio
from pathlib import Path
from typing import Union

import aiofiles


async def read_file_async(file_path: Union[str, Path]) -> str:
    """Read file content asynchronously."""
    async with aiofiles.open(file_path, "r", encoding="utf-8") as f:
        return await f.read()


async def write_file_async(file_path: Union[str, Path], content: str) -> None:
    """Write content to file asynchronously."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    async with aiofiles.open(path, "w", encoding="utf-8") as f:
        await f.write(content)


def read_file(file_path: Union[str, Path]) -> str:
    """Read file content synchronously."""
    return asyncio.run(read_file_async(file_path))


def write_file(file_path: Union[str, Path], content: str) -> None:
    """Write content to file synchronously."""
    asyncio.run(write_file_async(file_path, content))


def ensure_directory(directory: Union[str, Path]) -> Path:
    """Ensure directory exists, create if it doesn't."""
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return path
