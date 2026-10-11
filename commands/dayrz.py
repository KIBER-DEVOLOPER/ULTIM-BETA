"""Утилита расчёта разницы между датами для ULTIM BETA.

Использование: dayrz <дата1> <дата2> (Формат: ДД.ММ.ГГГГ)
"""
import sys
import os
from datetime import datetime

# Фирменная полная палитра из 12 цветов ULTIM BETA
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def run(args=None):
    if args is None:
        args = []

    print(f"\n {P}{B}=== СИСТЕМНЫЙ КАЛЬКУЛЯТОР ВРЕМЕНИ ULTIM BETA ==={E}")

    # Проверка синтаксиса
    if len(args) < 2:
        print(f" {R}[!] Ошибка: Недостаточно аргументов.{E}")
        print(f" {W}Использование:{E} {C}dayrz ДД.ММ.ГГГГ ДД.ММ.ГГГГ{E}")
        print(f" {GR}Пример: dayrz 05.10.2026 19.10.2026{E}\n")
        return

    date_str1 = args[0].strip()
    date_str2 = args[1].strip()

    try:
        # Парсим строки в полноценные объекты дат
        date1 = datetime.strptime(date_str1, "%d.%m.%Y")
        date2 = datetime.strptime(date_str2, "%d.%m.%Y")

        # Считаем абсолютную разницу (модуль), чтобы не важно было, какую дату ввели первой
        delta = abs((date2 - date1).days)

        # Переводим в недели и остаток дней
        weeks = delta // 7
        remaining_days = delta % 7

        print(f" {Y}●{E} Первая дата:  {W}{date_str1}{E}")
        print(f" {Y}●{E} Вторая дата:  {W}{date_str2}{E}")
        print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
        print(f" {G}[+] ОБЩАЯ РАЗНИЦА:{E} {B}{Y}{delta}{E} {W}дн.{E}")

        if weeks > 0:
            print(f" {GR}В переводе:     {E}{G}{weeks}{E} {W}нед. и{E} {G}{remaining_days}{E} {W}дн.{E}")
        print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}\n")

    except ValueError:
        print(f" {R}[- ] КРИТИЧЕСКАЯ ОШИБКА: Неверный формат дат!{E}")
        print(f" {W}Убедись, что вводишь существующие даты через точку в формате ДД.ММ.ГГГГ{E}")
        print(f" {GR}Пример правильного ввода: 05.10.2026{E}\n")


if __name__ == "__main__":
    run(sys.argv[1:])
