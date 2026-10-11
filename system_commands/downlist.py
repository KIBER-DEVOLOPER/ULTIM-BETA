"""Выводит список всех скачанных файлов в папке downloads."""
import os
import sys
import time


def slow_print(text, delay=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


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
    # Находим путь к папке проекта (на уровень выше от commands/downlist.py)
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    target_dir = os.path.join(base_path, "Downloads")

    print(f"{G}●{E} Содержимое папки: {C}{target_dir}{E}")

    if not os.path.exists(target_dir):
        slow_print(f"{G}●{E}{Y} Папка{E} {C}'downloads'{E} {Y}ещё не создана. Сначала скачай что-нибудь!{E}")
        return

    files = os.listdir(target_dir)

    if not files:
        slow_print(f"{Y}●{E} В папке пока пусто.")
    else:
        for i, file in enumerate(files, 1):
            size = os.path.getsize(os.path.join(target_dir, file)) / 1024
            print(f"{B}{L}{i}{E}. {C}{file}{E} ({size:.2f} KB)")


if __name__ == "__main__":
    run([])
