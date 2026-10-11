"""Интерактивная консольная мини-игра Угадай число против ИИ."""

import random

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
    print(f"\n   {G}●{E} {C}Модуль{E} {GR}»{E} {B}FUN: QUIZ-GAME v1.0{E}")
    print(f"   {G}●{E} {W}Задача{E} {GR}»{E} {Y}ИИ загадал число от 1 до 50. У тебя 5 попыток!{E}\n")

    secret_number = random.randint(1, 50)
    attempts = 5

    for i in range(1, attempts + 1):
        try:
            guess = input(f"   {C}[Попытка {i}/{attempts}]{E} {W}Введи число:{E} ").strip()
            if not guess: continue

            guess = int(guess)
            if guess == secret_number:
                print(
                    f"\n   {G}● ПОБЕДА!{E} {W}Ты угадал число {G}{secret_number}{E}! Система полностью разблокирована.{E}\n")
                return
            elif guess < secret_number:
                print(f"   {Y}»{E} {GR}Загаданное число БОЛЬШЕ.{E}")
            else:
                print(f"   {Y}»{E} {GR}Загаданное число МЕНЬШЕ.{E}")
        except ValueError:
            print(f"   {R}[!] Ошибка: Вводи только целые числа.{E}")
        except KeyboardInterrupt:
            print(f"\n   {R}● Игра прервана.{E}\n")
            return

    print(f"\n   {R}● ИГРА ОКОНЧЕНА.{E} {W}Попытки кончились. Загаданное число было:{E} {Y}{secret_number}{E}\n")
