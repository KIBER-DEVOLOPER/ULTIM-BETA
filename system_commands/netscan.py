"""Утилита сканирования локальной сети для ULTIM BETA.

Использование: net_scanner
"""
import sys
import os
import subprocess
import re

# Наша фирменная палитра из 12 цветов ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def run(args=None):
    print(f"\n {P}{B}=== СЕТЕВОЙ СКАНЕР ЛОКАЛЬНОЙ СЕТИ ULTIM BETA ==={E}")
    print(f" {GR}Перехват системных ARP-таблиц маршрутизации...{E}\n")

    try:
        # Вызываем нативную команду arp -a в обход консоли Windows
        # Кодировка cp866 нужна, чтобы русские буквы в выводе Windows не превращались в иероглифы
        output = subprocess.check_output("arp -a", shell=True).decode("cp866", errors="ignore")

        # Регулярное выражение для поиска IP и MAC-адресов в строках
        ip_pattern = r"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"
        mac_pattern = r"([0-9a-fA-F]{2}[-:][0-9a-fA-F]{2}[-:][0-9a-fA-F]{2}[-:][0-9a-fA-F]{2}[-:][0-9a-fA-F]{2}[-:][0-9a-fA-F]{2})"

        lines = output.splitlines()

        print(f"   {C}{B}{'IP-АДРЕС УСТРОЙСТВА':<18} {'ФИЗИЧЕСКИЙ MAC-АДРЕС':<22} {'ТИП':<10}{E}")
        print(f" {GR}━" * 56 + f"{E}")

        device_count = 0

        for line in lines:
            # Ищем IP и MAC в текущей строке вывода
            ip_match = re.search(ip_pattern, line)
            mac_match = re.search(mac_pattern, line)

            if ip_match and mac_match:
                ip = ip_match.group(1)
                mac = mac_match.group(1).upper()

                # Определяем тип записи (статический или динамический)
                type_net = "Динамик" if "динамич" in line.lower() or "dynamic" in line.lower() else "Статик"

                # Подсвечиваем шлюз (обычно заканчивается на .1) сочным цветом
                if ip.endswith(".1"):
                    print(f"   {G}{ip:<18}{E} {Y}{mac:<22}{E} {R}[ ШЛЮЗ ]{E}")
                else:
                    print(f"   {W}{ip:<18}{E} {GR}{mac:<22}{E} {C}{type_net:<10}{E}")

                device_count += 1

        print(f" {GR}━" * 56 + f"{E}")
        if device_count > 0:
            print(f" {G}[+] СКАНИРОВАНИЕ ЗАВЕРШЕНО:{E} Найдено {Y}{device_count}{E} активных узлов в кэше сети.\n")
        else:
            print(f" {R}[!] Локальные устройства в ARP-кэше пока не зафиксированы.{E}\n")

    except Exception as e:
        print(f" {R}[- ] КРИТИЧЕСКАЯ ОШИБКА СКАНЕРА: {e}{E}\n")


if __name__ == "__main__":
    run([])
