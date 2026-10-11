"""Случайная идея от скуки. Использование: bored"""
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

C, G, Y, E, B, R, W = ('\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m', '\033[37m')


def run(args):
    print(f" {Y}●{E} Подбираю занятие для тебя...")

    try:
        # Используем открытый API со случайными активностями
        url = "https://apphost.page"
        response = requests.get(url, timeout=5, verify=False)
        data = response.json()

        # API отдает данные на английском, так что сделаем простой перевод основных типов для стиля
        a_type = data.get('type', 'разное')
        translations = {
            "education": "Обучение", "recreational": "Отдых", "social": "Общение",
            "diy": "Своими руками", "charity": "Добрые дела", "cooking": "Кулинария",
            "relaxation": "Релакс", "music": "Музыка", "busywork": "Дела по дому"
        }
        ru_type = translations.get(a_type, a_type.capitalize())

        print(f"\n {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
        print(f"  {G}●{E} {B}Категория:{E} {Y}{ru_type}{E}")
        print(f"  {G}●{E} {B}Идея:{E}      {W}{data.get('activity')}{E}")
        print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}\n")
        
    except Exception as e:
        print(f" {R}● Сервер скуки занят. Попробуй позже или напиши 'todo'.{E}")