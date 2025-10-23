from __future__ import annotations

from aiogram import Router, types, F
from aiogram.filters import CommandStart

router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: types.Message) -> None:
    user = message.from_user
    await message.answer(
        f"Hello {user.full_name if user else 'there'}!\nThis is a clean aiogram v3 bot skeleton."
    )
