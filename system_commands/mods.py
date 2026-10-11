# system_commands/mods.py
"""Управление модификациями ОС ULTIM BETA"""
import sys
from pathlib import Path

# Цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m')


def run(args):
    """Умеет отключать и включать моды прямо во время работы"""
    ultim = sys.modules.get("ultim_core_api")
    if not ultim: return

    # БЕЗОПАСНО вытаскиваем единый список заблокированных из памяти sys
    disabled_mods = getattr(sys, "autom_disabled_mods", [])

    if args and len(args) >= 2:
        action = str(args[0]).lower().strip()
        target_mod = str(args[1]).lower().strip()

        if action == "disable":
            if target_mod == "mods":
                print(f" {R}[!] Нельзя отключить сам менеджер модов!{E}")
                return
            if target_mod in ultim.ROOT.get("Commands", {}):
                if target_mod not in disabled_mods:
                    disabled_mods.append(target_mod)
                    sys.autom_disabled_mods = disabled_mods
                print(f" {R}[-]{W} Мод {Y}{target_mod}{W} успешно {R}[ ОТКЛЮЧЕН ]{E}")
                return
            print(f" {R}[!] Мод '{target_mod}' не найден в системе.{E}")
            return

        elif action == "enable":
            if target_mod in disabled_mods:
                disabled_mods.remove(target_mod)
                sys.autom_disabled_mods = disabled_mods
                print(f" {G}[+]{W} Мод {Y}{target_mod}{W} снова {G}[ АКТИВИРОВАН ]{E}")
                return
            print(f" {Y}[!] Мод '{target_mod}' и так активен или не найден.{E}")
            return

    # === 1.txt. АВТО-ВЫРАВНИВАНИЕ ===
    parent_dir = Path(ultim.ROOT["Paths"]["ROOT"])
    mods_list = []
    max_name_len = 12

    for cmd_name, cmd_info in ultim.ROOT.get("Commands", {}).items():
        folder = cmd_info.get("folder", "commands")
        if folder != "Mods": continue

        file_name = cmd_info.get("file", "")
        display_name = file_name.removesuffix('.py')

        if not any(m['file'] == file_name for m in mods_list):
            file_path = parent_dir / folder / file_name
            file_size = f"{file_path.stat().st_size / 1024:.1f} Кб" if file_path.exists() else "н/д"

            mods_list.append({
                "name": display_name, "file": file_name, "size": file_size, "cmd": cmd_name
            })
            if len(display_name) > max_name_len:
                max_name_len = len(display_name)

    # === 2. СТРОИМ ТАБЛИЦУ С АВТО-ШИРИНОЙ СТОЛБЦОВ ===
    max_name_len += 2
    line_width = max_name_len + 45

    print(f"\n{Y}" + "=" * line_width + f"{E}")
    print(f" {C}{' МОД':<{max_name_len}} | {'ТИП':<4} | {'РАЗМЕР':<6} | {'ПОДРОБНЫЙ СТАТУС ОШИБКИ ИЛИ СБОЯ'}{E}")
    print(f" {W}" + "-" * line_width + f"{E}")

    for m in mods_list:
        # ИСПОЛЬЗУЕМ ТОТ ЖЕ САМЫЙ ЕДИНЫЙ СПИСОК ДЛЯ ПРОВЕРКИ СТАТУСА!
        if m["cmd"] in disabled_mods:
            status_str = f"{R}❌ ОТКЛЮЧЕН ПОЛЬЗОВАТЕЛЕМ{E}"
        elif not (parent_dir / "Mods" / m["file"]).exists():
            status_str = f"{R}❌ Файл физически отсутствует на диске!{E}"
        else:
            status_str = f"{G}АКТИВЕН (ОК){E}"

        print(f"  {Y}{m['name']:<{max_name_len}}{E}| {G}Мод{E:<4} | {W}{m['size']:<6} | {status_str}")

    print(f"{Y}" + "=" * line_width + f"{E}\n")
