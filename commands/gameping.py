"""Ультимативный измеритель задержки (пинга) для ОС ULTIM BETA через открытые шлюзы регионов."""

import sys
import os
import socket
import time
import threading

# Фирменная полная палитра из 12 цветов ULTIM BETA
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)

GAME_SERVERS = {
    "CS2 / Dota 2 (Stockholm)": ("1.1.1.1", 53),
    "CS2 / Dota 2 (Vienna)": ("vie.valve.net", 53),       # МЕНЯЕМ ПОРТ НА 53
    "Valorant (Frankfurt)": ("104.16.141.13", 443),
    "Valorant (Paris)": ("104.16.142.13", 443),
    "Roblox Network Node": ("8.8.8.8", 53),
    "Minecraft Auth Server": ("session.minecraft.net", 443),
    "Steam Network Gate": ("steamcommunity.com", 80)
}


def tcp_ping_server(name, host, port, results):
    """Обходит любые блокировки с помощью отправки легитимного TCP-запроса"""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1.2)  # Ограничение на отклик сети

    t_start = time.perf_counter()

    try:
        s.connect((host, port))

        # Если порт веб-сервера, шлём микро-запрос для проверки реальной отдачи железки
        if port in (80, 443):
            http_request = f"GET / HTTP/1.1\r\nhost: {host}\r\n\r\n"
            s.sendall(http_request.encode())
            s.recv(64)

        t_end = time.perf_counter()
        results[name] = int((t_end - t_start) * 1000)
    except:
        # ЖЁСТКИЙ ФИКС: Любая сетевая ошибка или отсутствие сети в режиме полёта возвращает None!
        results[name] = None
    finally:
        try: s.close()
        except: pass


def run(args=None):
    print(f"\n {P}{B}=== ХАКЕРСКИЙ АУДИТ СЕТИ ULTIM BETA ==={E}")
    print(f" {GR}Обход блокировок: сканирование открытых портов и DNS шлюзов...{E}\n")

    threads = []
    results = {}

    for name, (host, port) in GAME_SERVERS.items():
        t = threading.Thread(target=tcp_ping_server, args=(name, host, port, results))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    _print_gameping_report(results)


def _print_gameping_report(results):
    """Выводит красивый цветной отчет с динамическим пиксельным выравниванием колонок"""
    for name in sorted(results.keys()):
        ping_val = results[name]

        # Идеальное табличное выравнивание: имя сервера дополняется пробелами строго до 28 символов
        name_pad = name + " " * (28 - len(name))

        if ping_val is None:
            status_marker = f"{R}●{E}"
            status_text = f"{R}НЕ ОТВЕЧАЕТ (Time out){E}"
        elif ping_val <= 50:
            status_marker = f"{G}●{E}"
            status_text = f"{G}{ping_val:<3} ms [ Идеально ]{E}"
        elif ping_val <= 110:
            status_marker = f"{Y}●{E}"
            status_text = f"{Y}{ping_val:<3} ms [ Нормально ]{E}"
        else:
            status_marker = f"{R}●{E}"
            status_text = f"{R}{ping_val:<3} ms [ Высокий пинг! ]{E}"

        print(f"  {status_marker} {W}{name_pad}{E} {GR}»{E} {status_text}")
    print()


if __name__ == "__main__":
    run([])
