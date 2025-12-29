from dataclasses import dataclass
import re
from enum import Enum

from aiogram.types import inline_keyboard_markup


@dataclass()
class InlineButtonSetting:
    text: str = None
    callback: str = None
    url: str = None


class ParseModes(Enum):
    MARKDOWN_V2 = 'MarkdownV2'


@dataclass
class MessageSetting:
    def __init__(self, text: str=None, keyboard: inline_keyboard_markup=None, parse_mode:ParseModes=None):
        self.text = text
        self.keyboard = keyboard
        self.parse_mode = parse_mode.value if parse_mode is not None else None