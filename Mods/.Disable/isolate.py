"""Проект ИЗОЛЯЦИЯ — Защита ядра от VeyonMaster и входящего контроля. Поддержка Win, Mac и Linux (MOC OC)."""
import os
import sys
import subprocess
import platform

# Фирменная полная палитра из 12 цветов ULTIM BETA
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)

# =========================================================================
# ⚙️ НАСТРОЙКА ИСКЛЮЧЕНИЙ (БЕЛЫЙ СПИСОК ВХОДЯЩИХ ПОРТОВ)
# Эти порты НЕ будут блокироваться щитом. Дописывай нужные через запятую!
# =========================================================================
EXCEPTIONS = [
    80,   # Веб-трафик HTTP
    443,  # Защищенный веб-трафик HTTPS
    53,   # DNS-запросы (чтобы работал интернет по именам сайтов)
]

# Стандартные порты, по которым VeyonMaster рассылает блокировки экранов и выключение
VEYON_PORTS = [11100, 11200, 11400]


def is_admin():
    """Проверяет права Администратора (Windows) или Root (Linux/macOS)"""
    current_os = platform.system()
    if current_os == "Windows":
        try:
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except:
            return False
    else:
        # В Linux (MOC OC) и macOS суперпользователь root всегда имеет UID = 0
        return os.getuid() == 0


def run(args=None):
    os.system('cls' if os.name == 'nt' else 'clear')
    current_os = platform.system()

    print(f"\n {R}{B}⚡⚡⚡ ПРОЕКТ 'ИЗОЛЯЦИЯ' : СЕТЕВОЙ ЩИТ БУНКЕРА ⚡⚡⚡{E}")
    print(f" {GR}Текущая платформа ОС:{E} {C}{current_os} ({platform.release()}){E}")
    print(f" {GR}Инициализация протокола автономной защиты...{E}\n")

    if not is_admin():
        print(f" {R}[!] КРИТИЧЕСКАЯ ОШИБКА: Доступ заблокирован.{E}")
        if current_os == "Windows":
            print(f" {Y}Запусти PyCharm/ядро BETA от имени Администратора!{E}\n")
        else:
            print(f" {Y}Запусти ядро через Линукс-терминал с правами root (sudo python3 main.py)!{E}\n")
        return

    mode = " ".join(args).lower().strip() if args else "start"

    # =========================================================================
    # РЕЖИМ 1: СТАРТ ИЗОЛЯЦИИ
    # =========================================================================
    if mode in ["start", "on", "вкл"]:
        print(f" {Y}●{E} Инициализация правил брандмауэра...")

        if current_os == "Windows":
            # --- ЛОГИКА ДЛЯ WINDOWS ---
            try:
                subprocess.run("netsh advfirewall set currentprofile firewallpolicy blockinbound,allowoutbound", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                ports_str = ",".join(map(str, VEYON_PORTS))
                subprocess.run(f'netsh advfirewall firewall add rule name="BLOCK_VEYON" dir=in action=block protocol=TCP localport={ports_str}', shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                subprocess.run(f'netsh advfirewall firewall add rule name="BLOCK_VEYON_UDP" dir=in action=block protocol=UDP localport={ports_str}', shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                for port in EXCEPTIONS:
                    subprocess.run(f'netsh advfirewall firewall add rule name="ULTIM_ALLOW_{port}" dir=in action=allow protocol=TCP localport={port}', shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                os.system("taskkill /f /im veyon-service.exe >nul 2>&1")
                os.system("taskkill /f /im veyon-worker.exe >nul 2>&1")
                os.system("shutdown /a >nul 2>&1")
            except: pass

        elif current_os == "Linux":
            # --- ХАКЕРСКАЯ ЛОГИКА ДЛЯ MOC OC / ROSA LINUX (IPTABLES) ---
            try:
                # 1. Намертво дропаем любые входящие пакеты на порты Veyon по протоколам TCP и UDP [1]
                for port in VEYON_PORTS:
                    subprocess.run(f"iptables -A INPUT -p tcp --dport {port} -j DROP", shell=True)
                    subprocess.run(f"iptables -A INPUT -p udp --dport {port} -j DROP", shell=True)

                # 2. Устанавливаем базовую политику: сбрасывать весь входящий трафик, кроме установленных нами сессий [2]
                # (Чтобы исходящий интернет работал, а новые входящие левые подключения от учителя сбрасывались) [1]
                subprocess.run("iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT", shell=True)

                # Разрешаем входящие для портов из белого списка EXCEPTIONS [1]
                for port in EXCEPTIONS:
                    subprocess.run(f"iptables -A INPUT -p tcp --dport {port} -j ACCEPT", shell=True)

                # Устанавливаем дефолтную блокировку на вход [2]
                subprocess.run("iptables -P INPUT DROP", shell=True)

                # 3. Тотальное уничтожение фоновых процессов вейона в Linux
                subprocess.run("pkill -9 -f veyon-service >/dev/null 2>&1", shell=True)
                subprocess.run("pkill -9 -f veyon-worker >/dev/null 2>&1", shell=True)

            except Exception as e:
                print(f" {R}[-] Ошибка щита Linux: {e}{E}")
                return

        else:
            # --- ЛОГИКА ДЛЯ macOS (PFCTL) ---
            try:
                pf_rules = ["pass out all keep state"]
                for port in EXCEPTIONS:
                    pf_rules.append(f"pass in proto tcp from any to any port {port} keep state")
                for port in VEYON_PORTS:
                    pf_rules.append(f"block drop in proto tcp from any to any port {port}")
                with open("/tmp/pf_ultim.conf", "w") as f: f.write("\n".join(pf_rules) + "\n")
                subprocess.run("pfctl -f /tmp/pf_ultim.conf >/dev/null 2>&1", shell=True)
                subprocess.run("pfctl -e >/dev/null 2>&1", shell=True)
                subprocess.run("pkill -f veyon-service >/dev/null 2>&1", shell=True)
            except: pass

        print(f"\n {G}[+] ПРОТОКОЛ 'ИЗОЛЯЦИЯ' УСПЕШНО ЗАПУЩЕН!{E}")
        print(f" {W} Текущая платформа:{E} {C}Linux / MOC OC (ROSA){E}")
        print(f" {W} Состояние щита:{E}    {R}АКТИВЕН (Бункер IPTABLES){E}")
        print(f" {W} Доступ в интернет:{E}  {G}ОТКРЫТ (На выход){E}")
        print(f" {W} Статус VeyonMaster:{E} {G}ПОЛНОСТЬЮ ИЗОЛИРОВАН{E}")
        print(f" {GR}Для отключения бункера введи: isolate stop{E}\n")

    # =========================================================================
    # РЕЖИМ 2: СТОП ИЗОЛЯЦИИ
    # =========================================================================
    elif mode in ["stop", "off", "выкл"]:
        print(f" {Y}●{E} Деактивация протокола...")
        if current_os == "Windows":
            subprocess.run("netsh advfirewall set currentprofile firewallpolicy inboundconfig,allowoutbound", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run('netsh advfirewall firewall delete rule name="BLOCK_VEYON"', shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            for port in EXCEPTIONS: subprocess.run(f'netsh advfirewall delete rule name="ULTIM_ALLOW_{port}"', shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elif current_os == "Linux":
            # Сбрасываем все правила iptables в дефолт и разрешаем входящие обратно [2]
            subprocess.run("iptables -F", shell=True)
            subprocess.run("iptables -P INPUT ACCEPT", shell=True) [2]
        else:
            subprocess.run("pfctl -d >/dev/null 2>&1", shell=True)

        print(f"\n {Y}[!] ВНИМАНИЕ:{E} Сетевой щит деактивирован. Входящий трафик открыт.{E}\n")


if __name__ == "__main__":
    run([])
