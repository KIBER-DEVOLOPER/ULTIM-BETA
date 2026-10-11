"""Конвертер систем счисления для ULTIM BETA. Использование: inf_convert <число> <из_какой>"""
import os
import sys

# Фирменные цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)

def run(args):
    os.system('cls')

    # Если аргументы не переданы через консоль беты, включаем интерактивный ввод
    if not args or len(args) < 2:
        print(f"\n {P}{B}=== ULTIM CC CONVERTER v1.0 ==={E}")
        num_str = input(f" {W}Введите число для перевода:{E} {C}").strip()
        base_from = input(f" {W}Из какой системы счисления (2, 8, 10, 16)?{E} {G}").strip()
    else:
        # Корректно вытаскиваем элементы из списка аргументов ядра беты
        num_str = str(args[0]).strip()
        base_from = str(args[1]).strip()

    try:
        base_from = int(base_from)
        if base_from not in (2, 8, 10, 16):
            print(f" {R}[!] Ошибка: Поддерживаются только системы 2, 8, 10, 16.{E}")
            return

        # Переводим исходное число в десятичное целое для базиса
        dec_num = int(num_str, base_from)
    except ValueError:
        print(f" {R}[!] Ошибка: Число '{num_str}' не соответствует {base_from}-ичной системе!{E}")
        return
    except:
        print(f" {R}[!] Системная ошибка ввода параметров.{E}")
        return

    # Переводим во все доступные системы
    res_bin = bin(dec_num)[2:]
    res_oct = oct(dec_num)[2:]
    res_dec = str(dec_num)
    res_hex = hex(dec_num)[2:].upper()

    # === ЖЕЛЕЗНЫЙ РАСЧЁТ ШИРИНЫ ДЛЯ ИДЕАЛЬНОГО ВЫРАВНИВАНИЯ РАМОК ===
    # 1. Шапка (NEXUS CC ENGINE)
    # Вычисляем чистый текст без кодов цветов для верхней карточки
    part1 = f"Исходное число: {num_str}"
    part2 = f"Основание: {base_from}"
    center_sep = " | "
    total_len = len(part1) + len(center_sep) + len(part2)

    # Выравниваем шапку под фиксированную ширину 46 символов
    p1_pad = part1 + " " * (20 - len(part1)) if len(part1) < 20 else part1
    p2_pad = part2 + " " * (20 - len(part2)) if len(part2) < 20 else part2

    print(f"\n {P}{B}┏━━━━━━━━━━━━━━━ BETA _CORE_ INF ━━━━━━━━━━━━━━━┓{E}")
    print(f" ┃ {W}{p1_pad}{E} {GR}│{E} {W}{p2_pad}{E}   ┃")
    print(f" ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{E}\n")

    # 2. Основная таблица результатов
    # Подгоняем пробелы под результаты перевода динамически (длина поля результата 19 символов)
    r_bin_pad = res_bin + " " * (19 - len(res_bin))
    r_oct_pad = res_oct + " " * (19 - len(res_oct))
    r_dec_pad = res_dec + " " * (19 - len(res_dec))
    r_hex_pad = res_hex + " " * (19 - len(res_hex))

    print(f"   {GR}┏━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓{E}")
    print(f"   {GR}┃{E} {C}{B}Система счисления{E}    {GR} ┃{E} {G}{B}Результат перевода{E}  {GR}┃{E}")
    print(f"   {GR}┣━━━━━━━━━━━━━━━━━━━━━━━╋━━━━━━━━━━━━━━━━━━━━━┫{E}")
    print(f"   {GR}┃{E} {W}2-ичная (Двоичная){E}   {GR} ┃{E} {Y}{r_bin_pad}{E} {GR}┃{E}")
    print(f"   {GR}┃{E} {W}8-ичная (Восьмерич.){E}  {GR}┃{E} {Y}{r_oct_pad}{E} {GR}┃{E}")
    print(f"   {GR}┃{E} {W}10-ичная (Десятич.){E}   {GR}┃{E} {Y}{r_dec_pad}{E} {GR}┃{E}")
    print(f"   {GR}┃{E} {W}16-ичная (Шестнадцат.){E}{GR}┃{E} {Y}{r_hex_pad}{E} {GR}┃{E}")
    print(f"   {GR}┗━━━━━━━━━━━━━━━━━━━━━━━┻━━━━━━━━━━━━━━━━━━━━━┛{E}\n")

    # Пошаговый лог
    print(f"   {B}{P} ИНФО:{E} {W}Число в десятичной системе равно {G}{res_dec}{E}.")
    if base_from == 10:
        print(f"   {W}Для перевода в 2-ичную делите {res_dec} на 2, собирая остатки снизу вверх.{E}")
    print(f" {GR}────────────────────────────────────────────────{E}\n")

if __name__ == "__main__":
    run(["78", "10"])
