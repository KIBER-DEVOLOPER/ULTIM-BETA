"""Мониторинг скорости сети. Использование: netspeed"""
import time
import psutil

C, G, Y, E, B, GR, W = ('\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[90m', '\033[37m')


def run(args):
    print(f" {Y}●{E} Анализ сетевого потока... {G}[Ctrl+C для выхода]{E}\n")
    try:
        old_value = psutil.net_io_counters()
        while True:
            time.sleep(1)
            new_value = psutil.net_io_counters()

            # Считаем разницу за 1.txt секунду и переводим в Мегабиты
            dl = (new_value.bytes_recv - old_value.bytes_recv) / 1024 / 1024 * 8
            up = (new_value.bytes_sent - old_value.bytes_sent) / 1024 / 1024 * 8

            print(f"  {GR}»»{E} {W}СКАЧИВАНИЕ:{E} {G}{dl:.2f} Mbps{E} {GR}|{E} {W}ОТДАЧА:{E} {C}{up:.2f} Mbps{E}      ",
                  end="\r")
            old_value = new_value
    except KeyboardInterrupt:
        print(f"\n\n {Y}●{E} Мониторинг сети завершен.")
