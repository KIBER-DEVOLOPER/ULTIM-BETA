"""Открывает папку с загрузками в Проводнике Windows."""
import os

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
    # Определяем путь к папке проекта
    current_script_path = os.path.dirname(os.path.abspath(__file__))
    base_path = os.path.dirname(current_script_path)
    target_dir = os.path.join(base_path, "Downloads")

    # Если папки еще нет, скажем об этом
    if not os.path.exists(target_dir):
        print(f"{Y}● Папка {E}{C}'{target_dir}'{E} {Y}еще не создана. Скачай что-нибудь сначала!{E}")
        return

    print(f"{C}● Открываю папку с загрузками: {target_dir}{E}")

    try:
        # В Windows эта команда открывает папку в Проводнике
        os.startfile(target_dir)
    except Exception as e:
        print(f"{R}● Не удалось открыть папку: {e}{E}")


if __name__ == "__main__":
    run([])
