from aiogram import Dispatcher
from . import start

__all__ = ["register_routers"]

def register_routers(dispatcher: Dispatcher) -> None:
    dispatcher.include_router(start.router)
