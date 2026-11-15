import random

def calculate_compatibility(zodiac1, zodiac2):
    # Словарь со стихиями знаков зодиака
    elements = {
        'oven': 'Огонь', 'lev': 'Огонь', 'strelec': 'Огонь',
        'telec': 'Земля', 'deva': 'Земля', 'kozerog': 'Земля',
        'blizneci': 'Воздух', 'vesi': 'Воздух', 'vodoley': 'Воздух',
        'rak': 'Вода', 'skorpion': 'Вода', 'ribi': 'Вода'
    }
    
    el1 = elements.get(zodiac1, 'Неизвестно')
    el2 = elements.get(zodiac2, 'Неизвестно')
    
    # Базовый расчет процентов на основе совпадения стихий
    if el1 == el2:
        love_pct = random.randint(85, 98)
        friend_pct = random.randint(80, 95)
        work_pct = random.randint(75, 90)
        verdict = f"Прекрасная совместимость! Ваши знаки принадлежат к одной стихии ({el1}). Вы понимаете друг друга с полуслова."
    elif (el1 == 'Огонь' and el2 == 'Воздух') or (el1 == 'Воздух' and el2 == 'Огонь') or (el1 == 'Земля' and el2 == 'Вода') or (el1 == 'Вода' and el2 == 'Земля'):
        love_pct = random.randint(75, 88)
        friend_pct = random.randint(85, 95)
        work_pct = random.randint(70, 85)
        verdict = f"Очень гармоничный союз. Стихия {el1} и стихия {el2} отлично дополняют и подпитывают друг друга."
    else:
        love_pct = random.randint(50, 74)
        friend_pct = random.randint(60, 79)
        work_pct = random.randint(65, 88)
        verdict = f"Интересный союз противоположностей. Стихии {el1} и {el2} требуют притирки, но вместе вы можете горы свернуть."

    return {
        "love": love_pct,
        "friendship": friend_pct,
        "work": work_pct,
        "text": verdict
    }
