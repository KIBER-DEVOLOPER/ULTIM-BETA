# Mods/clicker.py
"""Скрытый фоновый кликер и магазин U-Coins (команда: clicker)"""

import sys
import os
import json
import threading
import time
import ctypes

# Базовая палитра цветов (по умолчанию)
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m')

clear_timer = None


def apply_purchased_theme(theme_name):
    """Динамически переключает цвета запущенного ядра при покупке темы"""
    global C, G, Y, B, R, GR, K, P, L, W
    if theme_name == "matrix":  # Хакерская Матрица (Максимум зелёного)
        C, G, Y = '\033[92m', '\033[32m', '\033[92m'
        P, L, W = '\033[32m', '\033[92m', '\033[32m'
    elif theme_name == "cyberpunk":  # Неоновый Киберпанк (Розовый и Циан)
        C, G, Y = '\033[96m', '\033[95m', '\033[93m'
        P, L, W = '\033[95m', '\033[96m', '\033[37m'
    elif theme_name == "classic":  # Базовая палитра ULTIM BETA
        C, G, Y = '\033[96m', '\033[92m', '\033[93m'
        P, L, W = '\033[94m', '\033[33m', '\033[37m'


def init(ultim):
    """Этот блок запускается ядром автоматически при старте системы"""
    base_dir = ultim.ROOT["Paths"]["ROOT"]
    config_dir = os.path.join(base_dir, "Configs")
    if not os.path.exists(config_dir):
        os.makedirs(config_dir)

    config_file = os.path.join(config_dir, "clicker_save.json")
    sys.ultim_clicker_file = config_file
    sys.ultim_clicker_data = None

    if os.path.exists(config_file):
        try:
            with open(config_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                if data and "balance" in data:
                    sys.ultim_clicker_data = data
                else:
                    sys.ultim_clicker_data = {"balance": 0, "click_power": 1, "dev_license": False, "theme": "classic"}
        except:
            sys.ultim_clicker_data = {"balance": 0, "click_power": 1, "dev_license": False, "theme": "classic"}
    else:
        sys.ultim_clicker_data = {"balance": 0, "click_power": 1, "dev_license": False, "theme": "classic"}

    # Гарантируем наличие новых ключей в ОЗУ, чтобы не упасть при старых сейвах
    if "dev_license" not in sys.ultim_clicker_data: sys.ultim_clicker_data["dev_license"] = False
    if "theme" not in sys.ultim_clicker_data: sys.ultim_clicker_data["theme"] = "classic"

    # Применяем сохранённую тему оформления при старте
    apply_purchased_theme(sys.ultim_clicker_data["theme"])

    threading.Thread(target=background_clicker_loop, daemon=True).start()


def run(args):
    """Срабатывает как полноценная команда, когда ты пишешь 'clicker' в консоли"""
    if not sys.modules.get("ultim_core_api") and not getattr(sys, "ultim_clicker_data", None):
        # Хакерский обход: если запуск автономный, всё равно даём работать с sys-апи
        if not getattr(sys, "ultim_clicker_data", None):
            print(f" {R}[!] Ошибка: Глобальное сохранение экономики не найдено в ОЗУ.{E}")
            return

    data = sys.ultim_clicker_data
    upgrade_cost = data["click_power"] * 15
    args_str = " ".join(args).lower() if isinstance(args, list) else str(args).lower()

    # =========================================================================
    # ПОДМОДУЛЬ: ВИТРИНА МАГАЗИНА (clicker shop)
    # =========================================================================
    if "shop" in args_str or "магазин" in args_str:
        print(f"\n {K}┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
        print(f" ┃ {Y}🏪 ULTIM BETA OFFICIAL CUSTOM SHOP v1.0{K}                ┃")
        print(f" ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{E}")
        print(f"   {W}Ваш баланс:{E} {Y}{data['balance']} U-Coins{E}\n")
        print(f"   {C}[ ЛИЦЕНЗИИ И МОДЫ ]{E}")
        status_lic = f"{G}(КУПЛЕНО){E}" if data.get("dev_license", False) else f"{L}100 000 U-Coins{E}"
        print(f"   {W}1. Лицензия Разработчика {GR}(Скрипт loai_code){E} │ {status_lic}")

        print(f"\n   {C}[ СТИЛИ И ОФОРМЛЕНИЕ КОНСОЛИ ]{E}")
        status_t1 = f"{G}(АКТИВНО){E}" if data.get("theme") == "classic" else f"{W}Свободно{E}"
        status_t2 = f"{G}(КУПЛЕНО){E}" if data.get("theme") == "matrix" else f"{L}50 000 U-Coins{E}"
        status_t3 = f"{G}(КУПЛЕНО){E}" if data.get("theme") == "cyberpunk" else f"{L}50 000 U-Coins{E}"
        print(f"   {W}2. Тема 'Classic'  {GR}(Бирюзовый/Зелёный дефолт){E}  │ {status_t1}")
        print(f"   {W}3. Теma 'Matrix'   {GR}(Хакерский неоново-зелёный){E}  │ {status_t2}")
        print(f"   {W}4. Тема 'Cyberpunk'{GR}(Яркий розово-циановый стиль){E} │ {status_t3}")
        print(f"   {GR}--------------------------------------------------------{E}")
        print(f"   {W}Для покупки товара напиши:{E} {C}clicker buy <номер_товара>{E}\n")
        return

    # =========================================================================
    # ПОДМОДУЛЬ: ОБРАБОТКА ПОКУПОК (clicker buy)
    # =========================================================================
    if "buy" in args_str:
        # Проверяем, какой номер товара ввёл Миша (buy 1, buy 2 и т.д.)
        item_num = "".join([c for c in args_str if c.isdigit()])

        # Покупка Силы Клика (старая стандартная логика, если номер товара не указан или равен 0)
        if not item_num:
            if data["balance"] >= upgrade_cost:
                data["balance"] -= upgrade_cost
                data["click_power"] += 1
                with open(sys.ultim_clicker_file, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4, ensure_ascii=False)
                print(f"\n {G}[+]{W} Сила клика прокачана! Текущая мощность: {Y}{data['click_power']}{E}\n")
            else:
                print(f"\n {R}[!] Недостаточно U-Coins для клика! Нужно: {Y}{upgrade_cost}{E}\n")
            return

        # Покупка 1: Лицензия Разработчика (loai_code)
        if item_num == "1":
            if data.get("dev_license", False):
                print(f"\n {Y}[●] У вас уже есть эта лицензия!{E}\n")
            elif data["balance"] >= 100000:
                data["balance"] -= 100000
                data["dev_license"] = True
                with open(sys.ultim_clicker_file, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4, ensure_ascii=False)
                print(f"\n {G}[+]{W} УСПЕШНО! Куплена Лицензия Разработчика. Мод {C}loai_code{W} разблокирован!{E}\n")
            else:
                print(f"\n {R}[!] Недостаточно U-Coins! Стоимость лицензии: {Y}100 000{E}\n")

        # Активация 2: Дефолтная тема
        elif item_num == "2":
            data["theme"] = "classic"
            with open(sys.ultim_clicker_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            apply_purchased_theme("classic")
            print(f"\n {G}[●]{W} Активирована стандартная тема оформления!{E}\n")

        # Покупка/Активация 3: Матрица
        elif item_num == "3":
            # Проверяем, куплена ли она уже (пока сделаем покупку сразу при списании баланса)
            if data["balance"] >= 50000 or data.get("theme") == "matrix":
                if data.get("theme") != "matrix":
                    data["balance"] -= 50000
                data["theme"] = "matrix"
                with open(sys.ultim_clicker_file, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4, ensure_ascii=False)
                apply_purchased_theme("matrix")
                print(f"\n {G}[+]{W} Стиль МАТРИЦА успешно активирован на всё ядро!{E}\n")
            else:
                print(f"\n {R}[!] Недостаточно U-Coins! Нужно: {Y}50 000{E}\n")

        # Покупка/Активация 4: Киберпанк
        elif item_num == "4":
            if data["balance"] >= 50000 or data.get("theme") == "cyberpunk":
                if data.get("theme") != "cyberpunk":
                    data["balance"] -= 50000
                data["theme"] = "cyberpunk"
                with open(sys.ultim_clicker_file, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4, ensure_ascii=False)
                apply_purchased_theme("cyberpunk")
                print(f"\n {G}[+]{W} Стиль СИБЕРПАНК успешно активирован на всё ядро!{E}\n")
            else:
                print(f"\n {R}[!] Недостаточно U-Coins! Нужно: {Y}50 000{E}\n")
        return

    # СТАНДАРТНЫЙ ИНТЕРФЕЙС КЛИКЕРА (Если вызван без аргументов)
    print(f"\n {K}┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
    print(f" ┃ {Y}ULTIM COIN CLICKER v1.0{K}                   ┃")
    print(f" ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{E}")
    print(f"   {W}Баланс аккаунта:{E} {Y}{data['balance']} U-Coins{E}")
    print(f"   {W}Сила клика (за Клик):{E} {G}+{data['click_power']} U-Coin{E}")
    print(f"   {W}Цена улучшения клика:{E} {L}{upgrade_cost} U-Coins{E}")
    print(f"   {GR}--------------------------------------------{E}")
    print(f"   {W}Для прокачки силы клика пиши:{E} {C}clicker buy{E}")
    print(f"   {W}Для открытия магазина кастомизации:{E} {Y}clicker shop{E}\n")


def clear_notification():
    try:
        sys.stdout.write("\033[s\033[H\033[99C            \033[u")
        sys.stdout.flush()
    except:
        pass


def background_clicker_loop():
    """Фоновый движок с проверкой глобального черного списка модов"""
    global clear_timer
    pressed_states = {key: False for key in range(0x08, 0x5B)}

    while True:
        try:
            disabled_mods = getattr(sys, "autom_disabled_mods", [])
            if "clicker" in disabled_mods:
                time.sleep(0.5)
                continue

            for key in pressed_states.keys():
                is_pressed = bool(ctypes.windll.user32.GetAsyncKeyState(key) & 0x8000)

                if is_pressed and not pressed_states[key]:
                    data = getattr(sys, "ultim_clicker_data", None)
                if is_pressed and not pressed_states[key]:
                    data = getattr(sys, "ultim_clicker_data", None)
                    if data is not None and "balance" in data:
                        data["balance"] += data["click_power"]

                        # Сохраняем в твой файл конфигурации
                        with open(sys.ultim_clicker_file, "w", encoding="utf-8") as fc:
                            json.dump(data, fc, indent=4, ensure_ascii=False)

                        sys.stdout.write(f"\033[s\033[H\033[99C\033[91m+{data['click_power']} U-Coin \033[u")
                        sys.stdout.flush()

                        if clear_timer is not None:
                            clear_timer.cancel()
                        clear_timer = threading.Timer(2.0, clear_notification)
                        clear_timer.start()

                pressed_states[key] = is_pressed
            time.sleep(0.01)
        except:
            time.sleep(0.1)
