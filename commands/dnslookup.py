"""Прямой и обратный DNS поиск IP-адресов и сайтов."""

import socket

# Цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
        '\033[96m',  # C -Циан (голубой)
        '\033[92m',  # G -Зелёный
        '\033[93m',  # Y -Жёлтый
        '\033[0m',   # E -Сброс цвета (End)
        '\033[1m',   # B -Жирный шрифт
        '\033[91m',  # R -Красный
        '\033[90m',  # GR -Тёмно-серый (полупрозрачный)
        '\033[95m',  # K -Фиолетовый/пурпурный
        '\033[94m',  # P -Синий
        '\033[33m',  # L -Золотой/тёмно-жёлтый
        '\033[37m',  # W -Белый
        '\033[4m')   # U -Подчёркнутый текст


def run(args):
    """Основная функция для диспетчера run_command"""
    if not args:
        print(f"  {R}[!] Ошибка: Укажите цель. Пример: dnslookup google.com{E}")
        return

    target = args[0]
    try:
        # Проверяем, ввел ли пользователь IP-адрес
        socket.inet_aton(target)
        # Если это IP, выполняем обратный поиск (Reverse DNS)
        try:
            host_name, _, _ = socket.gethostbyaddr(target)
            print(f"   {G}●{E} {B}Имя хоста для {target}{E} {GR}»{E} {host_name}")
        except socket.herror:
            print(f"  {R}[-] Не удалось найти доменное имя для IP {target}.{E}")
    except socket.error:
        # Если это домен, выполняем прямой поиск
        try:
            ip_address = socket.gethostbyname(target)
            print(f"   {G}●{E} {B}IP-адрес для {target}{E} {GR}»{E} {ip_address}")
        except socket.gaierror:
            print(f"  {R}[-] Не удалось разрешить имя хоста {target}. Проверь ввод.{E}")
