"""Запуск эффекта Матрицы. Выход: Ctrl+C"""
import random, time, os, sys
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
    os.system('cls' if os.name == 'nt' else 'clear')
    chars = "0101010101ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    width = 280  # Ширина потока

    try:
        while True:
            line = "".join(random.choice(chars) if random.random() > 0.05 else " " for _ in range(width))
            # Используем твой зеленый G
            sys.stdout.write(f"{G}{line}{E}\n")
            sys.stdout.flush()
            time.sleep(0.05)
    except KeyboardInterrupt:
        print(f"\n {R}● Матрица остановлена.{E}")
