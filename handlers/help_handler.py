from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from db_using.db_functions import remember_user_command
from utils.configuration import get_bot_speech
from utils.telegram_user import get_user_display_name

WAITING_FOR_SPEECH = 1

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_name = get_user_display_name(user)
    remember_user_command(user_name, 'help')

    await update.message.reply_text(get_bot_speech('messages.help'))
    return WAITING_FOR_SPEECH


async def deep_heart_user_speech(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    user = update.message.from_user
    user_name = get_user_display_name(user)
    remember_user_command(user_name, 'help/deep_heart_user_speech')
    await update.message.reply_text(get_bot_speech('messages.help_user_speech_reply'))
    return ConversationHandler.END
