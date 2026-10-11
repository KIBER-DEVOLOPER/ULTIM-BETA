"""Мгновенное сокращение длинных веб-ссылок через онлайн-сервис."""

import requests

# Цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
        '\033[96m',  # C -Циан (голубой)
        '\033[92m',  # G -Зелёный
        '\033[93m',  # Y -Жёлтый
        '\033[0m',   # E -Сброс цвета (End)
        '\033[1m',   # B -Жирный шрифт
        '\033[91m',  # R -Красный
        '\033[90m',  # GR -Тёмно-серый (полупрозрачный)
        '\033[95m',  # K -Фиолетовый/пурпурный
        '\033[94m',  # P -Синий
        '\033[33m',  # L -Золотой/тёмно-жёлтый
        '\033[37m',  # W -Белый
        '\033[4m')   # U -Подчёркнутый текст


def run(args):
    if not args:
        print(f"  {R}[!] Ошибка: Укажите ссылку для сокращения. Пример: shortlink https://google.com{E}")
        return

    # Если пользователь ввел аргумент строкой, берем первый элемент списка аргументов
    long_url = args[0] if isinstance(args, list) else args

    # Простейшая проверка структуры ссылки
    if not long_url.startswith(("http://", "https://")):
        long_url = "https://" + long_url

    print(f"  {Y}[●] Отправка запроса на сервер сокращения...{E}")

    try:
        api_url = "https://clck.ru?"
        response = requests.get(api_url, params={"url": long_url}, timeout=5)

        if response.status_code == 200:
            short_url = response.text.strip()
            print(f"\n   {G}●{E} {B}Оригинал{E}  {GR}»{E} {W}{long_url}{E}")
            print(f"   {G}●{E} {B}Результат{E} {GR}»{E} {C}{short_url}{E}\n")
        else:
            print(f"  {R}[!] Не удалось сократить ссылку. Код сервера: {response.status_code}{E}")

    except Exception as e:
        print(f"  {R}[!] Ошибка сети при генерации ссылки: {e}{E}")
