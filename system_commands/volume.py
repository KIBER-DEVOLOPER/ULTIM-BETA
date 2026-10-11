"""Изменяет громкость (0-100)"""

from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import sys
import re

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

# Словарь для перевода слов в цифры
WORDS_TO_NUM = {
    "ноль": 0, "один": 1, "два": 2, "три": 3, "четыре": 4, "пять": 5, "шесть": 6,
    "семь": 7, "восемь": 8, "девять": 9, "десять": 10, "двадцать": 20, "тридцать": 30,
    "сорок": 40, "пятьдесят": 50, "шестьдесят": 60, "семьдесят": 70, "восемьдесят": 80,
    "девяносто": 90, "сто": 100
}


def parse_volume_input(input_str):
    """Парсит строку с уровнем громкости (число или слово)"""
    input_str = input_str.lower().strip()

    # Если это слово из словаря
    if input_str in WORDS_TO_NUM:
        return WORDS_TO_NUM[input_str]

    # Если это число (включая десятичные)
    if re.match(r'^\d+(\.\d+)?$', input_str):
        return float(input_str)

    # Если число с % (например, "50%")
    if re.match(r'^\d+(\.\d+)?%$', input_str):
        return float(input_str.rstrip('%'))

    raise ValueError(f"Некорректный формат: {input_str}")


def run(args):
    if not args:
        print(f" {R}●{E} {Y}Укажи уровень громкости (0-100)!{E}")
        return

    try:
        # Склеиваем аргументы в одну строку
        val_str = "".join(map(str, args)).strip()

        # Парсим строку в число
        level = parse_volume_input(val_str)

        # Проверяем диапазон
        if not (0 <= level <= 100):
            print(f" {R}●{E} {R}Ошибка: введи число от 0 до 100.{E}")
            return

        # Устанавливаем громкость
        devices = AudioUtilities.GetSpeakers()
        volume = devices.EndpointVolume.QueryInterface(IAudioEndpointVolume)  # Ключевое изменение!
        volume.SetMasterVolumeLevelScalar(level / 100, None)

        print(f" {G}●{E} {W}Громкость установлена на:{E} {B}{L}{int(level)}%{E}")

    except ValueError as ve:
        print(f" {R}●{E} {R}Ошибка: {ve}{E}")
    except Exception as e:
        print(f" {R}●{E} {R}Ошибка при установке громкости: {e}{E}")


if __name__ == "__main__":
    run(sys.argv[1:])
