from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from db_using.db_functions import remember_user_command
from utils.configuration import get_bot_speech
from utils.telegram_user import get_user_display_name


WAITING_FOR_INTRO = 1


async def introduce_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_name = get_user_display_name(user)
    remember_user_command(user_name, 'introduce')
    await update.message.reply_text(get_bot_speech('messages.introduce'))
    return WAITING_FOR_INTRO


async def about_user(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    user = update.message.from_user
    user_name = get_user_display_name(user)
    remember_user_command(user_name, 'introduce/about_user')
    await update.message.reply_text(get_bot_speech('messages.introduce_user_reply'))
    return ConversationHandler.END


async def no_intro_yet(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(get_bot_speech('messages.no_intro_yet'))
