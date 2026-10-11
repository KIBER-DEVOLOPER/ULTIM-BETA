"""Счетчик до ДР. Использование: birthday (День.Месяц) 20.05"""
from datetime import datetime
import time
C, G, Y, E, B, R, W = ('\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m', '\033[37m')


def slow_print(text, delay=0.02):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def run(args):
    if not args: print(f" {R}●{E} Введи дату (День.Месяц)!"); return
    today = datetime.now()
    b_day = datetime.strptime(f"{args[0]}.{today.year}", "%d.%m.%Y")
    if b_day < today: b_day = b_day.replace(year=today.year + 1)
    diff = b_day - today
    print(f" {G}●{E} {W}До твоего дня рождения осталось:{E} {Y}{diff.days} дней{E}!")
