"""Быстрая проверка доступности веб-сайтов по сети."""

import requests
import time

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
        print(f"  {R}[!] Ошибка: Укажите сайт для проверки. Пример: webping vk.com{E}")
        return

    domain = args[0]
    # Форматируем адрес, если пользователь ввел его без http
    url = domain if domain.startswith(("http://", "https://")) else f"https://{domain}"

    print(f"  {Y}[*] Отправка запроса на {url}...{E}")
    start_time = time.time()

    try:
        response = requests.get(url, timeout=5)
        end_time = time.time()
        ping_ms = (end_time - start_time) * 1000

        if response.status_code == 200:
            status = f"{G}ONLINE (200 OK){E}"
        else:
            status = f"{Y}WARN (Код: {response.status_code}){E}"

        print(f"   {G}●{E} {B}Ресурс{E} {GR}»{E} {C}{domain}{E}")
        print(f"   {G}●{E} {B}Статус{E} {GR}»{E} {status}")
        print(f"   {G}●{E} {B}Задержка{E} {GR}»{E} {G}{ping_ms:.2f} мс{E}\n")

    except requests.exceptions.RequestException:
        print(f"   {R}●{E} {B}Ресурс{E} {GR}»{E} {C}{domain}{E}")
        print(f"   {R}●{E} {B}Статус{E} {GR}»{E} {R}OFFLINE (Нет ответа){E}\n")
