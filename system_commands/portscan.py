"""Сканирует открытые сетевые порты на указанном хосте/IP"""
import socket
import time


def slow_print(text, delay=0.01):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def run(args):
    # Цвета ULTIM ENGINE
    C, G, Y, E, B, R, GR, K, P, L, W, U = (
        '\033[96m',  # C -Циан (голубой)
        '\033[92m',  # G -Зелёный
        '\033[93m',  # Y -Жёлтый
        '\033[0m',  # E -Сброс цвета (End)
        '\033[1m',  # B -Жирный шрифт
        '\033[91m',  # R -Красный
        '\033[90m',  # GR -Тёмно-серый (полупрозрачный)
        '\033[95m',  # K -Фиолетовый/пурпурный
        '\033[94m',  # P -Синий
        '\033[33m',  # L -Золотой/тёмно-жёлтый
        '\033[37m',  # W -Белый
        '\033[4m')  # U -Подчёркнутый текст

    if not args:
        slow_print(f" {Y}●{E} Использование: {B}portscan <IP-адрес или сайт>{E} (Пример: portscan localhost)")
        return

    host = args[0]
    # Список популярных портов для быстрой проверки
    common_ports = {
        21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
        80: "HTTP", 110: "POP3", 443: "HTTPS", 3306: "MySQL",
        3389: "RDP", 25565: "Minecraft Server"
    }

    slow_print(f" {C}●{E} Инициализация сканирования для {B}{host}{E}...")

    try:
        target_ip = socket.gethostbyname(host)
        print(f" {GR}»{E} Целевой IP определен как: {target_ip}")
        print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")

        open_ports = 0
        for port, service in common_ports.items():
            # Создаем сокет с таймаутом, чтобы проверка шла быстро
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.3)

            result = s.connect_ex((target_ip, port))
            if result == 0:
                print(f"  {G}● PORT {port:<5}{E} [ОТКРЫТ]  {C}»{E} {B}{service}{E}")
                open_ports += 1
            s.close()

        print(f" {C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
        slow_print(f" {G}●{E} Сканирование завершено. Найдено открытых портов: {B}{open_ports}{E}")

    except socket.gaierror:
        print(f" {R}●{E} Ошибка: Не удалось разрешить имя хоста '{host}'.")
    except Exception as e:
        print(f" {R}●{E} Ошибка сканера: {e}")
