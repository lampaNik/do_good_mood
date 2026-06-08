from telegram import Update
from telegram.ext import ContextTypes
from utils.random_mood_phrases import random_phrases
from db_using.db_functions import remember_user_command
from utils.telegram_user import get_user_display_name


async def up_my_mood_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    up_mood_message = random_phrases()
    user = update.effective_user
    user_name = get_user_display_name(user)
    remember_user_command(user_name, 'up_my_mood', up_mood_message)
    await update.message.reply_text(up_mood_message)
