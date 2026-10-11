"""Генератор надежных паролей с автокопированием в буфер обмена Windows."""

import random
import string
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
    # Длина пароля по умолчанию — 12 символов, если пользователь не указал свою
    length = 12
    if args:
        try:
            length = int(args[0])
            if length < 4 or length > 64:
                print(f"  {R}[!] Ошибка: Длина пароля должна быть от 4 до 64 символов.{E}")
                return
        except ValueError:
            print(f"  {R}[!] Ошибка: Длина должна быть числом. Пример: passgen 16{E}")
            return

    # Набор символов: буквы (верхний/нижний регистр), цифры и спецзнаки
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = "".join(random.choice(chars) for _ in range(length))

    # Копирование в буфер обмена Windows через стандартную утилиту clip
    os.system(f"echo {password}| clip")

    print(f"\n   {G}●{E} {B}Сгенерирован пароль{E} {GR}»{E} {Y}{password}{E}")
    print(f"   {G}●{E} {C}Статус{E} {GR}»{E} {G}Успешно скопирован в буфер обмена!{E}\n")
