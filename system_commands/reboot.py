"""Перезапускает ULTIM BETA (OLD_EDT_Version)"""
import os
import sys
import subprocess


def run(args):
    # Цвета стиля
    C, Y, E, B = '\033[96m', '\033[93m', '\033[0m', '\033[1m'

    print(f"\n {Y}●{E} {B}REBOOT:{E} Перезапуск системы...")

    # 1.txt. Получаем пути к Python и к твоему ULTIMBETA.py
    # Используем sys.argv[0], так как в твоем ядре это путь к ULTIMBETA.py
    python_exe = sys.executable
    main_script = os.path.abspath(sys.argv[0])

    # 2. Формируем команду для запуска в НОВОМ окне
    # Кавычки "" после start обязательны — это заголовок окна
    cmd = f'start "" "{python_exe}" "{main_script}"'

    try:
        # Запускаем через shell, чтобы команда 'start' сработала
        subprocess.Popen(cmd, shell=True)

        # 3. Выходим из текущего процесса моментально
        os._exit(0)

    except Exception as e:
        print(f" Ошибка перезапуска: {e}")
