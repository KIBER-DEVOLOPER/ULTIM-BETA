"""Детальный мониторинг системы. Использование: system"""
import datetime
import os
import socket
import pyautogui
import psutil
import platform
import subprocess
import requests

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


def get_bar(percent):
    filled = int(percent / 10)
    return f"{G}●{E}" * filled + f"{GR}●{E}" * (10 - filled)


def run(args):
    # ==========================================
    # 1. БЛОК СБОРА ДАННЫХ (ЛОГИКА)
    # ==========================================
    try:
        # Аптайм
        boot_time = datetime.datetime.fromtimestamp(psutil.boot_time())
        uptime = datetime.datetime.now() - boot_time
        uptime_str = f"{int(uptime.total_seconds() // 3600)}ч {int((uptime.total_seconds() % 3600) // 60)}м"

        # Ресурсы
        cpu_p = psutil.cpu_percent(interval=0.5)
        ram = psutil.virtual_memory()
        ram_used = ram.used // (1024 ** 2)
        ram_total = ram.total // (1024 ** 2)

        # Диск D: (делаем безопасным, если диска D нет)
        try:
            disk = psutil.disk_usage('D:')
            disk_free = disk.free // (1024 ** 3)
        except:
            disk_free = 0

        # Сеть
        net = psutil.net_io_counters()
        net_recv = net.bytes_recv // (1024 ** 2)

        # Тип связи
        conn_type = "Неизвестно"
        for interface, stats in psutil.net_if_stats().items():
            if stats.isup and 'Loopback' not in interface:
                conn_type = "Wi-Fi" if "wlan" in interface.lower() or "wi-fi" in interface.lower() else "Ethernet"
                break

        # ==========================================
        # ЖЕЛЕЗО (Исправлено: убрали лишние отступы!)
        # ==========================================
        cpu_name = platform.processor() or "Не определен"
        if platform.system() == "Windows":
            try:
                # Вытягиваем точное маркетинговое имя процессора
                out = subprocess.check_output("wmic cpu get name", shell=True).decode('utf-8')
                lines = [line.strip() for line in out.split('\n') if line.strip()]
                if len(lines) > 1:
                    cpu_name = lines[1]
            except:
                pass

        gpu_name = "Не определена"
        try:
            gpu_raw = subprocess.check_output("wmic path win32_VideoController get name", shell=True).decode().split(
                '\n')
            gpu_lines = [g.strip() for g in gpu_raw if g.strip() and "Name" not in g]
            if gpu_lines:
                gpu_name = gpu_lines[0]
        except:
            pass

        # Дисплей и Герцовка
        screen_w, screen_h = pyautogui.size()
        try:
            ps_cmd = "Get-CimInstance -ClassName Win32_VideoController | Select-Object -ExpandProperty CurrentRefreshRate"
            refresh = subprocess.check_output(["powershell", "-Command", ps_cmd]).decode().strip()
            refresh_str = f"{refresh} Hz" if refresh and refresh != "0" else "60 Hz"
        except:
            refresh_str = "Нет данных"

        # Температура (Прячем системный текст ошибок через stderr)
        try:
            cmd = "wmic /namespace:\\\\root\\wmi PATH MSAcpi_ThermalZoneTemperature get CurrentTemperature"
            raw_t = subprocess.check_output(cmd, shell=True, stderr=subprocess.DEVNULL).decode().split('\n')
            clean_t = [t.strip() for t in raw_t if t.strip().isdigit()]
            temp_val = int((int(clean_t[0]) / 10) - 273.15) if clean_t else "N/A"
        except:
            temp_val = "Заблокировано"

        #Диски
        def get_disk_info(letter):
            try:
                d = psutil.disk_usage(f'{letter}:')
                return f"{d.free // (1024 ** 3)} ГБ / {d.total // (1024 ** 3)} ГБ"
            except:
                return f"{R}Отсутствует.{E}"

        disk_c = get_disk_info('C')
        disk_d = get_disk_info('D')
        disk_e = get_disk_info('E')

        # Сеть и питание
        # 1. Сетевой статус
        try:
            current_ip = requests.get('https://api.ipify.org', timeout=3).text
        except:
            current_ip = f"{R}ОФФЛАЙН{E}"
        local_ip = socket.gethostbyname(socket.gethostname())
        # Получение статуса батареи
        battery = psutil.sensors_battery()
        if battery:
            status = "Заряжается" if battery.power_plugged else "От батареи"
            bat_str = f"{battery.percent}% {status}"
        else:
            bat_str = "Стационарный ПК"


        # ==========================================
        # 2. БЛОК ОТОБРАЖЕНИЯ (ИНТЕРФЕЙС)
        # ==========================================
        print(f"\n {P}{B}=== ULTIM BETA DASHBOARD ==={E}")

        # Инфа о ПК
        print(f" {K}●{E} {W}ПК:{E} {B}{platform.node()}{E} {GR}| ОС: {platform.system()} {platform.release()}{E}")
        print(f" {K}●{E} {W}Без Перезагрузки:{E} {L}{uptime_str}{E} {W}| Связь: {C}{conn_type}{E}")

        # Спецификации
        print(f"\n {C}━ ЖЕЛЕЗО ━{E}")
        print(f" {K}●{E} {W}CPU:{E} {L}{cpu_name}{E}")
        print(f" {K}●{E} {W}GPU:{E} {L}{gpu_name}{E}")
        print(f" {K}🖥️{E} {W}Монитор:{E} {L}{screen_w}x{screen_h}{E} {GR}@{E} {L}{refresh_str}{E}")

        # Нагрузка
        print(f"\n {C}━ МОНИТОРИНГ ━{E}")
        print(f" {K}●{E} {W}Загрузка CPU:{E} {get_bar(cpu_p)} {Y}{cpu_p}%{E}")
        print(f" {K}●{E} {W}Память RAM:{E}   {get_bar(ram.percent)} {Y}{ram_used} / {ram_total} MB{E}")
        print(f" {K}●{E} {W}Диск (D:):{E}    {get_bar(disk.percent)} {C}{disk_free} GB свободно{E}")

        # Доп данные
        temp_color = R if isinstance(temp_val, int) and temp_val > 70 else G
        print(f"\n {C}━ СТАТУС ━{E}")
        print(f" {K}●{E} {W}Температура:{E} {temp_color}{temp_val}°C{E}")
        print(f" {K}●{E} {W}Трафик (Internet):{E} {G}{net_recv} MB{E}")

        #Диски
        print(f"\n {C}━ ДИСКИ ━{E}")
        print(f" {K}❏{E} {B}ДИСК C:{E}  {disk_c}")
        print(f" {K}❏{E} {B}ДИСК D:{E}  {disk_d}")
        print(f" {K}❏{E} {B}ДИСК E:{E}  {disk_e}")

        # Сеть и питание
        print(f"\n {C}━ СЕТЬ И ПИТАНИЕ ━{E}")
        print(f" {K}»{E} {B}СЕТЬ:{E}    Внешний IP {C}→{E} {G}{current_ip}{E}")
        print(f" {K}»{E} {B}СЕТЬ:{E}    ЛОКАЛЬНЫЙ IP {C}→{E} {G}{local_ip}{E}")
        print(f" {K}🔋{E}{B}ПИТАНИЕ:{E}       {Y}{bat_str}{E}")

        print(f"\n {P}{'━' * 35}{E}\n")

    except Exception as e:
        print(f"\n {R}●{E} {R}Критическая ошибка монитора: {e}{E}")


if __name__ == "__main__":
    run([])
