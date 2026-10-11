"""Глобальный поиск файлов по всем дискам системы (Например: Secret.txt) {ULT ENGINE EDITION}"""
import os
import sys
import subprocess
import platform
import string
import time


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


def get_drives():
    """Получает список всех активных дисков в Windows"""
    from ctypes import windll
    drives = []
    bitmask = windll.kernel32.GetLogicalDrives()
    for letter in string.ascii_uppercase:
        if bitmask & 1:
            drives.append(f"{letter}:\\")
        bitmask >>= 1
    return drives


def run(args):
    # Цвета стиля ULTIM ENGINE
    C, G, Y, E, B, R = '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m'

    # Если имя файла не введено в аргументах
    if not args:
        slow_print(f" {C}●{E} {B}ПОИСКОВЫЙ СКАНЕР:{E} Введите имя файла (например, data.txt):")
        target = input(f" {G}»{E} ").strip()
    else:
        target = " ".join(args)

    if not target:
        slow_print(f" {R}●{E} Ошибка: Пустое имя файла.")
        return

    slow_print(f" {C}●{E} Запуск глобального сканирования для: {B}{target}{E}...", 0.03)
    found_paths = []

    try:
        if platform.system() == "Windows":
            for drive in get_drives():
                # Используем системную команду where для быстрого поиска
                cmd = f'where /r {drive} "{target}" 2>nul'
                try:
                    result = subprocess.check_output(cmd, shell=True, text=True)
                    if result.strip():
                        found_paths.extend(result.strip().split('\n'))
                except:
                    continue
        else:
            # Для Linux/Mac используем find
            cmd = f'find / -name "{target}" 2>/dev/null'
            result = subprocess.check_output(cmd, shell=True, text=True)
            if result.strip():
                found_paths = result.strip().split('\n')

        if found_paths:
            slow_print(f"\n {G}━━━ [ ОБЪЕКТЫ ОБНАРУЖЕНЫ: {len(found_paths)} ] ━━━{E}")
            for path in found_paths:
                slow_print(f" {C}»{E} {path}")

            slow_print(f"\n {Y}●{E} Открыть папку первого объекта? [{G}Y{E}/{R}N{E}]")
            if input(f" {G}»{E} ").strip().upper() == "Y":
                folder = os.path.dirname(found_paths[0])
                if platform.system() == "Windows":
                    os.startfile(folder)
                else:
                    subprocess.Popen(['xdg-open', folder])
        else:
            slow_print(f" {R}●{E} Файл '{target}' не найден в системе.")

    except Exception as e:
        slow_print(f" {R}!!! ОШИБКА СКАНЕРА:{E} {e}")