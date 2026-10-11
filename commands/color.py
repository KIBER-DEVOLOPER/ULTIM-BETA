"""Открывает окно выбора цвета и выдает его коды."""
import tkinter as tk
from tkinter import colorchooser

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
    # Создаем невидимое окно для работы tkinter
    root = tk.Tk()
    root.withdraw()

    print(f"\n {G}●{E} {W}Открываю окно выбора цвета...{E}")

    # Запуск палитры
    color_code = colorchooser.askcolor(title="Выбери цвет для выдачи его 'HEX' и 'RGB' ")

    if color_code[1]:
        hex_code = color_code[1].upper()
        rgb_code = color_code[0]

        print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
        print(f"   {G}●{E} {B}HEX:{E} {Y}{hex_code}{E}")
        print(f"   {G}●{E} {B}RGB:{E} {Y}{rgb_code}{E}")
        print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
    else:
        print(f" {R}●{E} {Y}Выбор цвета отменен.{E}")

    root.destroy()


if __name__ == "__main__":
    run([])
