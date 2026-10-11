"""Таймер минут. Использование: timer 5"""
import time
import sys

C, G, Y, E, B, R = ('\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m')


def run(args):
    # Чистим аргументы и проверяем, что ввели число
    clean_arg = str(args).replace("[", "").replace("]", "").replace("'", "").strip()

    if not clean_arg or not clean_arg.isdigit():
        print(f" {R}●{E} Ошибка: укажите время в минутах. Например: timer 5")
        return

    minutes = int(clean_arg)
    # Переводим минуты в секунды для цикла
    total_seconds = minutes * 60

    print(f" {Y}●{E} Обратный отсчёт запущен на {C}{minutes}{E} мин. {G}[Ctrl+C для отмены]{E}\n")

    try:
        for i in range(total_seconds, 0, -1):
            # Раскладываем общие секунды на минуты и секунды для вывода
            mins, secs = divmod(i, 60)
            print(f"   ⏳ Осталось времени: {B}{Y}{mins:02d}:{secs:02d}{E} ", end="\r")
            time.sleep(1)

        print(f"\n\n {G}🎉 ВРЕМЯ ВЫШЛО!{E}")

        # Фирменный тройной писк Windows
        if sys.platform == "win32":
            import winsound
            for _ in range(3):
                winsound.Beep(1000, 400)
                time.sleep(0.1)

    except KeyboardInterrupt:
        print(f"\n\n {R}● Таймер прерван пользователем.{E}\n")
