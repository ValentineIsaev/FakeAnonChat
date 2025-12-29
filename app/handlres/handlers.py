from aiogram.dispatcher.router import Router
from aiogram.filters import StateFilter, CommandStart, CommandObject
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from .fsm import UserStates, AdminStates
from .msgs import (WAIT_MSG, ENTER_MSG, SUCCESSFUL_SEND_ANSWER, GET_ANSWER_MSG_TEXT, REPLY_BUTTON_TEXT,
                   TEXT_MESSAGE_RELPY, SEND_MSG, SUCCESSFUL_SEND_REPLY, GET_REPLY_TEXT, KEYBOARD_REPLY)

from app.constants.fsm_keys import FSMKeys

from app.types.utils import MessageSetting, InlineButtonSetting, ParseModes
from app.types.managers import AdminManager

from app.utils.message_utils import send_msg, get_callback_inline_keyboard
from app.utils.filters import CallbackFilter


router = Router()

async def enter_answer(msg: Message, state: FSMContext):
    await send_msg(msg.bot, ENTER_MSG, msg.chat.id)
    await state.set_state(UserStates.enter_answer)

@router.message(CommandStart())
async def start_handler(msg: Message, command: CommandObject, state: FSMContext):
    if command.args:
        await enter_answer(msg, state)
    else:
        await send_msg(msg.bot, WAIT_MSG, msg.chat.id)

@router.callback_query(CallbackFilter('repeat'))
async def callback_handler(cb: CallbackQuery, state: FSMContext):
    await enter_answer(cb.message, state)

@router.message(StateFilter(UserStates.enter_answer))
async def processing_enter_answer(msg: Message, state: FSMContext, chat_manager: AdminManager):
    await send_msg(msg.bot, SUCCESSFUL_SEND_ANSWER, msg.chat.id)
    await send_msg(msg.bot, WAIT_MSG, msg.chat.id)
    await state.set_state(UserStates.wait_reply)

    print(msg.text)
    recipients_ids = await chat_manager.get_recipients_chat_ids()
    for recipient_chat_id in recipients_ids:
        new_msg = MessageSetting(
            text=GET_ANSWER_MSG_TEXT,
            keyboard=get_callback_inline_keyboard(InlineButtonSetting(text=REPLY_BUTTON_TEXT,
                                                                      callback=f'send_reply={msg.chat.id}'))
        )
        await send_msg(msg.bot, new_msg, recipient_chat_id)
        await msg.bot.forward_message(recipient_chat_id, msg.chat.id, msg.message_id)
        await send_msg(msg.bot, MessageSetting(text=TEXT_MESSAGE_RELPY + '@' +msg.from_user.username), recipient_chat_id)

@router.callback_query(CallbackFilter('send_reply'))
async def processing_reply(cb: CallbackQuery, state: FSMContext):
    chat_id = int(cb.data.replace('send_reply=', ''))
    await state.update_data(**{FSMKeys.REPLY_CHAT_ID.value: chat_id})
    await state.set_state(AdminStates.enter_reply)

    await send_msg(cb.bot, SEND_MSG, cb.message.chat.id)

@router.message(StateFilter(AdminStates.enter_reply))
async def send_reply(msg: Message, state: FSMContext):
    await state.set_state(AdminStates.wait_answer)
    await send_msg(msg.bot, SUCCESSFUL_SEND_REPLY, msg.chat.id)

    chat_id: int = await state.get_value(FSMKeys.REPLY_CHAT_ID.value)
    new_msg = MessageSetting(text=GET_REPLY_TEXT+msg.text,
                             keyboard=KEYBOARD_REPLY,
                             parse_mode=ParseModes.MARKDOWN_V2)
    await send_msg(msg.bot, new_msg, chat_id)

@router.message(StateFilter(UserStates.wait_reply))
async def wait_reply(msg: Message):
    await send_msg(msg.bot, WAIT_MSG, msg.chat.id)
