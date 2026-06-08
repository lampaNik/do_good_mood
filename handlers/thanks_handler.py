from db_using.db_functions import remember_user_command
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from utils.configuration import get_app_setting, get_bot_speech
from utils.telegram_user import get_user_display_name
import os


WAITING_FOR_THANKS = 1


async def thanks_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_name = get_user_display_name(user)
    remember_user_command(user_name, 'thanks')
    await update.message.reply_text(get_bot_speech('messages.thanks'))
    return WAITING_FOR_THANKS


async def thanks_user_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    user = update.message.from_user
    user_text = update.message.text
    user_name = get_user_display_name(user)
    remember_user_command(user_name, 'thanks/thanks_user_text')

    pretty_text = get_bot_speech('messages.thanks_forward_template').format(
        user_name=user_name,
        user_text=user_text,
    )
    endpoint_id = os.getenv(get_app_setting('environment.endpoint_id'))
    if not endpoint_id:
        await update.message.reply_text(get_bot_speech('messages.thanks_missing_endpoint'))
        return ConversationHandler.END

    await context.bot.send_message(chat_id=endpoint_id, text=pretty_text)

    await update.message.reply_text(get_bot_speech('messages.thanks_sent'))
    return ConversationHandler.END
