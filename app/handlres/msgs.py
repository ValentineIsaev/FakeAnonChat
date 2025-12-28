from app.utils.message_utils import get_callback_inline_keyboard
from app.types.utils import MessageSetting, CallbackSetting, InlineButtonSetting, ParseModes

WAIT_MSG = MessageSetting(
    text='🔗 *Вот твоя личная ссылка*\\:\n\n'
         'https\\://t\\.me/anonquetsions\\_bot\\?start\\=5474749216\n\n'
         '*Опубликуй её и получай анонимные сообщения*',
    keyboard=get_callback_inline_keyboard(InlineButtonSetting(text='📨 Как получить больше смс', callback='-'),
                                          InlineButtonSetting(text='♻️ Кастомная ссылка', callback='-'),
                                          InlineButtonSetting(text='💬 Получить сообщение', callback='-')),
    parse_mode=ParseModes.MARKDOWN_V2
)

ENTER_MSG = MessageSetting(
    text='📨*Напиши прямо сюда в бота сообщение* и оно *АНОНИМНО* отправится человеку, который запостил ссылку\n'
           '\n☑️Можно отправлять только текст',
    keyboard=get_callback_inline_keyboard(InlineButtonSetting(text='Отмена❌', callback='-')),
    parse_mode=ParseModes.MARKDOWN_V2
)
SUCCESSFUL_SEND_ANSWER = MessageSetting(
    text='📨*Твое сообщение успешно отправлено…*',
    keyboard=get_callback_inline_keyboard(InlineButtonSetting(text='Отправить еще ✏️', callback='repeat'),),
    parse_mode=ParseModes.MARKDOWN_V2
)
GET_ANSWER_MSG_TEXT = 'Было получено сообщение:'
REPLY_BUTTON_TEXT = 'Ответить'
TEXT_MESSAGE_RELPY = 'Отправитель: '

SEND_MSG = MessageSetting(text='Отправь ответ:')

SUCCESSFUL_SEND_REPLY = MessageSetting(text='Успешно отправлено!')

GET_REPLY_TEXT = '📨 *Получено сообщение\\!*\n\n'
KEYBOARD_REPLY = get_callback_inline_keyboard(InlineButtonSetting(text='Ответить✍️', callback='repeat'),
                                              InlineButtonSetting(text='Узнать имя👀', callback='-'))
