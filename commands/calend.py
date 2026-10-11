"""Интерактивный цветной календарь для ОС ULTIM BETA."""

import sys
import calendar
from datetime import datetime

# Твоя фирменная полная палитра из 12 цветов ULTIM BETA
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)

# Перевод месяцев на русский язык для ядра Беты
MONTHS_RU = {
    1: "ЯНВАРЬ", 2: "ФЕВРАЛЬ", 3: "МАРТ", 4: "АПРЕЛЬ", 5: "МАЙ", 6: "ИЮНЬ",
    7: "ИЮЛЬ", 8: "АВГУСТ", 9: "СЕНТЯБРЬ", 10: "ОКТЯБРЬ", 11: "НОЯБРЬ", 12: "ДЕКАБРЬ"
}


def run(args=None):
    # Получаем текущую системную дату компьютера
    now = datetime.now()
    current_year = now.year
    current_month = now.month
    current_day = now.day
    cal = calendar.TextCalendar(calendar.MONDAY)
    month_weeks = cal.monthdayscalendar(current_year, current_month)
    print(f"\n {P}{B}=== СИСТЕМНЫЙ КАЛЕНДАРЬ ULTIM BETA ==={E}")
    month_name = MONTHS_RU[current_month]
    print(f" {Y}●{E} {B}{W}{month_name} {current_year}{E}")
    print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
    print(f"   {W}ПН  ВТ  СР  ЧТ  ПТ{E}  {L}СБ{E}  {R}ВС{E}")
    _print_calendar_matrix(month_weeks, current_day)


def _print_calendar_matrix(month_weeks, current_day):
    """Красиво выравнивает матрицу дней по столбцам и подсвечивает сегодняшнюю дату"""
    for week in month_weeks:
        week_row = " "  # Базовый отступ строки
        for day_idx, day in enumerate(week):
            # 1. Пустая ячейка соседнего месяца
            if day == 0:
                week_row += "    "

            # 2. СЕГОДНЯШНИЙ ДЕНЬ — просто делаем фиолетовым (K)
            elif day == current_day:
                week_row += f"  {G}{day:2d}{E}"

            # 3. ОБЫЧНЫЕ ДНИ
            else:
                if day_idx == 5:  # Суббота — Золотой
                    week_row += f"  {L}{day:2d}{E}"
                elif day_idx == 6:  # Воскресенье — Красный
                    week_row += f"  {R}{day:2d}{E}"
                else:  # Будни — Белый
                    week_row += f"  {W}{day:2d}{E}"

        print(week_row)
    print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}\n")


if __name__ == "__main__":
    run([])
