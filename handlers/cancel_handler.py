from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from db_using.db_functions import remember_user_command
from utils.configuration import get_bot_speech
from utils.telegram_user import get_user_display_name


async def cancel_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_name = get_user_display_name(user)
    remember_user_command(user_name, 'cancel')

    await update.message.reply_text(get_bot_speech('messages.cancel'))
    return ConversationHandler.END
