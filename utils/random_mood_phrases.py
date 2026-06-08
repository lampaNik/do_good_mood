import random

from utils.configuration import get_bot_speech


def get_all_phrases():
    return get_bot_speech('up_mood_phrases')


def random_phrases():
    all_phrases_data = get_all_phrases()
    random_type = random.choice(list(all_phrases_data))
    phrases_data = all_phrases_data[random_type]
    phrase = random.choice(phrases_data)
    return phrase
