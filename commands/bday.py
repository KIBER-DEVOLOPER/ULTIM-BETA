"""Запуск праздничного салюта в честь Дня Рождения Создателя! Использование: bday. Доступно только 20 июля."""

import os
import time
import random
from datetime import datetime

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


def run(args=None):
    """Вызывается твоим диспетчером run_command"""
    today = datetime.now()

    # Проверка, что сегодня действительно 20 июля
    if not (today.day == 20 and today.month == 7):
        print(f"  {R}[!] Команда заблокирована. Она работает только в День Рождения разработчика (20.07)!{E}")
        return

    # Запуск салюта (код логики находится в Части 2)
    _start_fireworks()


def _start_fireworks():
    """Внутренний метод отрисовки залпов салюта"""
    colors = [R, G, Y, C, P, W]
    print(f"\n  {Y}[●] Запуск праздничного салюта в честь создателя...{E}")
    time.sleep(1)

    try:
        for _ in range(6):  # 6 залпов салюта
            os.system('cls' if os.name == 'nt' else 'clear')
            clr = random.choice(colors)

            print("\n\n\n\n")
            print(f"                             {clr}     *     {E}")
            print(f"                             {clr}  *  *  *  {E}")
            print(f"                             {clr}* *  O  * *{E}")
            print(f"                             {clr}  *  *  *  {E}")
            print(f"                             {clr}     *     {E}")
            print(f"\n\n                 {clr}🔥 С ДНЕМ РОЖДЕНИЯ, МИША!!! 🔥{E}")

            time.sleep(0.4)
            os.system('cls' if os.name == 'nt' else 'clear')
            time.sleep(0.15)

        print(f"  {G}[●] Салют завершен! С праздником!{E}\n")
    except KeyboardInterrupt:
        pass
