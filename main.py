from dotenv import load_dotenv
from db_using.db_functions import init_database
from handlers.cancel_handler import cancel_command
from handlers.help_handler import help_command, deep_heart_user_speech, WAITING_FOR_SPEECH
from handlers.introduce_handler import introduce_command, about_user, WAITING_FOR_INTRO
from handlers.start_handler import start_command
from handlers.thanks_handler import thanks_command, thanks_user_text, WAITING_FOR_THANKS
from handlers.up_mood_handler import up_my_mood_command
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ConversationHandler
from utils.configuration import get_app_setting
import os


def main():
    load_dotenv()
    tg_token = os.getenv(get_app_setting('environment.api_token'))

    if not tg_token:
        raise RuntimeError(
            f"{get_app_setting('environment.api_token')} is not set. "
            "Add it to .env or environment variables."
        )

    init_database()

    # create tg-bot app
    application = ApplicationBuilder().token(tg_token).build()

    # /start command register
    start_handler = CommandHandler('start', start_command)
    application.add_handler(start_handler)

    # /help command register
    help_handler = ConversationHandler(
        entry_points=[CommandHandler('help', help_command)],
        states={
            WAITING_FOR_SPEECH: [MessageHandler(filters.TEXT & ~filters.COMMAND, deep_heart_user_speech)],
        },
        fallbacks=[CommandHandler('cancel', cancel_command)],
        allow_reentry=False,
    )
    application.add_handler(help_handler)

    # /introduce command register
    introduce_handler = ConversationHandler(
        entry_points=[CommandHandler('introduce', introduce_command)],
        states={
            WAITING_FOR_INTRO: [MessageHandler(filters.TEXT & ~filters.COMMAND, about_user)],
        },
        fallbacks=[CommandHandler('cancel', cancel_command)],
        allow_reentry=False,
    )
    application.add_handler(introduce_handler)

    # /up_my_mood command register
    up_my_mood_handler = CommandHandler('up_my_mood', up_my_mood_command)
    application.add_handler(up_my_mood_handler)

    # /cancel command register
    cancel_handler = CommandHandler('cancel', cancel_command)
    application.add_handler(cancel_handler)

    # /thanks command register
    thanks_handler = ConversationHandler(
        entry_points=[CommandHandler('thanks', thanks_command)],
        states={
            WAITING_FOR_THANKS: [MessageHandler(filters.TEXT & ~filters.COMMAND, thanks_user_text)],
        },
        fallbacks=[CommandHandler('cancel', cancel_command)],
        allow_reentry=False,
    )
    application.add_handler(thanks_handler)

    # launch
    application.run_polling()


if __name__ == '__main__':
    main()
