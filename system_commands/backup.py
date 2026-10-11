"""Резервное копирование проекта в отдельную папку ULTBACK."""
import os
import zipfile
import time
import sys


def slow_print(text, delay=0.01):
    for char in text:
        print(char, end='', flush=True)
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
    # 1. Определяем пути
    # Путь к папке проекта (ULTIM ENGINE)
    project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    # Путь "рядом" с проектом для папки ULTBACK
    root_dir = os.path.dirname(project_dir)
    backup_root = os.path.join(root_dir, "ULTBACK")

    # 2. Создаем папку ULTBACK, если её еще нет
    if not os.path.exists(backup_root):
        os.makedirs(backup_root)
        slow_print(f" {K}●{E} {W}Создана папка для бэкапов:{E} {C}ULTBACK{E}")

    # 3. Генерируем имя архива с поддержкой аргументов-комментариев в круглых скобках
    date_str = time.strftime('%Y_%m_%d_%H%M')

    # Проверяем, передал ли Миша аргументы
    if args:
        comment = " ".join(args).strip()
        # Если аргумент не пустой, склеиваем по твоему ТЗ
        zip_name = f"BETA_BACKUP_{date_str} ({comment}).zip"
    else:
        # Стандартный бэкап без комментариев
        zip_name = f"BETA_BACKUP_{date_str}.zip"

    zip_path = os.path.join(backup_root, zip_name)

    slow_print(f" {K}●{E} {C}Подготовка к архивации...{E}")

    try:
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(project_dir):
                # Игнорируем лишний мусор
                if any(x in root for x in ['venv', '__pycache__', '.idea', '.git', 'Downloads', 'Ai_Models', 'Sys_File']):
                    continue

                for file in files:
                    full_path = os.path.join(root, file)
                    # Создаем относительный путь, чтобы в архиве всё было красиво
                    rel_path = os.path.relpath(full_path, project_dir)
                    zipf.write(full_path, rel_path)

        slow_print(f" {G}●{E} {W}Бэкап готов:{E} {L}{zip_name}{E}")
        slow_print(f"   {GR}» Путь:{E} {GR}{backup_root}{E}")

    except Exception as e:
        slow_print(f" {R}●{E} {R}Ошибка архивации:{E} {W}{e}{E}")


if __name__ == "__main__":
    run([])
