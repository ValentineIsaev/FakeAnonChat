from aiogram.fsm.state import State, StatesGroup

class UserStates(StatesGroup):
    enter_answer = State()
    wait_reply = State()

class AdminStates(StatesGroup):
    enter_reply = State()
    wait_answer = State()

