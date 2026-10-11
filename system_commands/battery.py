"""Утилита мониторинга аккумулятора ULTIM BETA с цветным статус-баром."""

import sys
import time
import psutil

# Твоя фирменная полная палитра из 12 цветов ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def run(args=None):
    battery = psutil.sensors_battery()
    if not battery:
        print(f"\n {R}●{E} {Y} Аккумулятор не обнаружен. Это стационарный ПК.{E}\n")
        return

    percent = battery.percent
    power_plugged = battery.power_plugged

    if percent <= 20:
        bar_color = R
    elif percent <= 50:
        bar_color = Y
    else:
        bar_color = G

    # Строим шкалу индикатора (всего 20 делений)
    bars_count = int(percent / 5)
    bar_string = f"{bar_color}{'█' * bars_count}{GR}{'░' * (20 - bars_count)}{E}"
    _print_battery_report(percent, power_plugged, bar_string, battery.secsleft)


def _print_battery_report(percent, power_plugged, bar_string, secsleft):
    """Выводит красивый цветной отчет о состоянии аккумулятора в консоль"""
    print(f"\n {P}{B}=== АУДИТ ПИТАНИЯ ULTIM ENGINE ==={E}")
    print(f" {C}●{E} {W}Заряд системы:{E}  [{bar_string}] {B}{percent}%{E}")

    # Определяем статус подключения кабеля питания
    if power_plugged:
        status_text = f"{G}Питание от сети ⚡ (Заряжается){E}"
    else:
        status_text = f"{Y}Автономная работа от АКБ{E}"
    print(f" {C}●{E} {W}Статус кабеля:{E}  {status_text}")

    # Расчет оставшегося времени работы
    if power_plugged:
        time_text = f"{GR}Время неограниченно (Сеть стабильна){E}"
    elif secsleft == psutil.POWER_TIME_UNKNOWN:
        time_text = f"{Y}Калибровка таймера Windows...{E}"
    else:
        hours = secsleft // 3600
        minutes = (secsleft % 3600) // 60
        time_text = f"{L}{hours} ч. {minutes} мин.{E}"

    print(f" {C}●{E} {W}Осталось работы:{E} {time_text}\n")


if __name__ == "__main__":
    run([])
