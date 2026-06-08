from db_using.db_functions import init_database
from utils.configuration import get_app_setting, get_bot_speech
from utils.random_mood_phrases import random_phrases


def main():
    init_database()
    assert get_app_setting('database.user_logs_table')
    assert get_bot_speech('messages.start')
    phrase = random_phrases()
    assert isinstance(phrase, str)
    assert phrase
    print('Smoke test passed.')


if __name__ == '__main__':
    main()
