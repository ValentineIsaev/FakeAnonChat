from dataclasses import dataclass
import re
from enum import Enum

from aiogram.types import inline_keyboard_markup


@dataclass()
class InlineButtonSetting:
    text: str = None
    callback: str = None
    url: str = None


@dataclass
class CallbackSetting:
    _CALLBACK_STRUCTURE = r'^[^:]+/[^:]+/[^:]+$'

    scope: str
    subscope: str | None = None
    action: str | None = None

    def __str__(self):
        return self.callback

    @property
    def callback(self):
        return f'{self.scope}/{self.subscope}/{self.action}'

    @staticmethod
    def decode_callback(callback: str) -> tuple[str, str, str]:
        if re.search(CallbackSetting._CALLBACK_STRUCTURE, callback):
            return callback.split('/')
        raise ValueError(f'This is not a callback: {callback}')

    @staticmethod
    def encode_callback(scope: str, subscope: str, action: str) -> str:
        return f'{scope}/{subscope}/{action}'


class ParseModes(Enum):
    MARKDOWN_V2 = 'MarkdownV2'


@dataclass
class MessageSetting:
    def __init__(self, text: str=None, keyboard: inline_keyboard_markup=None, parse_mode:ParseModes=None):
        self.text = text
        self.keyboard = keyboard
        self.parse_mode = parse_mode.value if parse_mode is not None else None