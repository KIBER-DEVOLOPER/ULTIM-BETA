"""Высокоточный консольный секундомер для ОС ULTIM BETA."""

import sys
import time
import msvcrt  # Модуль Windows для мгновенного перехвата нажатий клавиш

# Твоя фирменная полная палитра из 12 цветов ULTIM BETA
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def run(args=None):
    print(f"\n {P}{B}=== СЕКУНДОМЕР ULTIM BETA ==={E}")
    print(f" {C}●{E} {W}Управление:{E} {G}[Space]{E} - Круг | {R}[Enter]{E} - Стоп")
    print(f" {GR} Нажми любую клавишу для СТАРТА...{E}", end="", flush=True)

    msvcrt.getch()  # Ждем стартового нажатия
    print("\r" + " " * 45 + "\r", end="")  # Стираем подсказку старта

    start_time = time.time()
    laps = []
    lap_number = 1

    while True:
        current_time = time.time() - start_time
        hours = int(current_time // 3600)
        minutes = int((current_time % 3600) // 60)
        seconds = int(current_time % 60)
        milliseconds = int((current_time - int(current_time)) * 100)
        print(f"\r {Y}●{E} {W}Время:{E} {C}{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:02d}{E} ", end="",
              flush=True)
        if msvcrt.kbhit():
            key = msvcrt.getch()
            if _handle_stopwatch_keys(key, current_time, laps):
                break

        time.sleep(0.01)  # Задержка для экономии ресурсов CPU


def _handle_stopwatch_keys(key, current_time, laps):
    """Обрабатывает нажатия клавиш Пробел (круг) и Enter (стоп)"""
    # Если нажат Enter (код \r или \n в Windows) — останавливаем секундомер
    if key in (b'\r', b'\n'):
        print(f"\n\n {R}●{E} {Y}Секундомер остановлен.{E}")
        if laps:
            print(f" {C}●{E} {W}Всего зафиксировано кругов:{E} {B}{len(laps)}{E}\n")
        else:
            print()
        return True  # Сигнал для выхода из цикла while

    # Если нажат Пробел (код b' ') — фиксируем круг
    if key == b' ':
        hours = int(current_time // 3600)
        minutes = int((current_time % 3600) // 60)
        seconds = int(current_time % 60)
        milliseconds = int((current_time - int(current_time)) * 100)

        lap_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:02d}"
        laps.append(lap_str)

        # Печатаем зафиксированный круг на новой строке, не ломая основной таймер
        lap_num = len(laps)
        print(f"\n   {G}└─ Круг {lap_num:02d}:{E} {L}{lap_str}{E}")

    return False


if __name__ == "__main__":
    run([])
