from aiogram import Bot
from .config_obj import MessageSetting

async def send_msg(bot: Bot, new_msg: MessageSetting, chat_id: int):
    await bot.send_message(chat_id, text=new_msg.text, reply_markup=new_msg.keyboard, parse_mode=new_msg.parse_mode,
                           disable_web_page_preview=True)
