"""Автоматическая проверка целостности структуры папок и файлов Беты."""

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
    # Корень проекта (выходим из папки commands на уровень выше)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    target_folders = ["system_commands", "commands"]

    print(f"\n  {Y}[●] Запуск самодиагностики ядра ULTIM BETA...{E}")
    fixed_count = 0

    for folder in target_folders:
        folder_path = os.path.join(base_dir, folder)

        # Проверяем физическое наличие самой папки
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            print(f"   {R}●{E} {W}Папка:{E} {Y}{folder:<15}{E} {R}ОТСУТСТВОВАЛА (Создана){E}")
            fixed_count += 1

        # Проверяем наличие критического файла __init__.py для импорта
        init_file = os.path.join(folder_path, "__init__.py")
        if not os.path.exists(init_file):
            with open(init_file, "w", encoding="utf-8") as f:
                pass  # Создаем пустой файл
            print(f"   {Y}●{E} {W}Файл:{E}  {C}{folder + '/__init__.py':<20}{E} {G}ВОССТАНОВЛЕН{E}")
            fixed_count += 1

    if fixed_count == 0:
        print(f"   {G}●{E} {B}Статус системы{E} {GR}»{E} {G}Ошибок не обнаружено. Структура идеальна!{E}{C} P.S Ничего не идеально!{E}\n")
    else:
        print(f"   {G}●{E} {B}Ремонт{E} {GR}»{E} {Y}Успешно исправлено дефектов: {fixed_count}.{E}\n")
