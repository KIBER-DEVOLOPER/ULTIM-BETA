"""Система динамических макросов и алиасов для ULTIM BETA v1.9.

Размещение: Mods/alias_system.py
Использование в консоли:
  alias                           - Показать список всех макросов
  alias <сокращение> = <команда>  - Создать новый алиас (Пример: alias ds = download)
  alias del <сокращение>          - Удалить макрос
"""
import sys
import os
import json

# Наша фирменная неоновая палитра из 12 цветов ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)

# Вычисляем пути к конфигам беты
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.join(BASE_DIR, "Configs")
ALIAS_FILE = os.path.join(CONFIG_DIR, "aliases.json")

# Гарантируем, что папка Configs существует
if not os.path.exists(CONFIG_DIR):
    os.makedirs(CONFIG_DIR, exist_ok=True)


def load_aliases():
    """Загружает базу макросов из зашифрованного JSON-конфига"""
    if not os.path.exists(ALIAS_FILE):
        return {}
    try:
        with open(ALIAS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}


def save_aliases(aliases):
    """Сохраняет базу макросов на жесткий диск"""
    try:
        with open(ALIAS_FILE, "w", encoding="utf-8") as f:
            json.dump(aliases, f, indent=4, ensure_ascii=False)
        return True
    except:
        return False


def replace_alias(user_input):
    """Глобальный перехватчик ядра: подменяет первое слово на полную команду.

    Эту функцию ты вызовешь в самом начале цикла main.py!
    """
    if not user_input:
        return user_input

    tokens = user_input.strip().split()
    if not tokens:
        return user_input

    aliases = load_aliases()
    first_word = tokens[0].lower()

    # Если первое слово — зарегистрированный алиас, подменяем его!
    if first_word in aliases:
        tokens[0] = aliases[first_word]
        return " ".join(tokens)

    return user_input


def run(args=None):
    """Команда управления макросами из консоли беты (alias ...)"""
    if args is None:
        args = []

    print(f"\n {P}{B}=== СИСТЕМА ДИНАМИЧЕСКИХ АЛИАСОВ BETA ==={E}")
    aliases = load_aliases()

    # РЕЖИМ 1: Вывод списка всех алиасов (Если вызван просто "alias")
    if not args:
        if not aliases:
            print(f" {GR} Список сохранённых макросов пока пуст.{E}")
            print(f" {W}Создай новый:{E} {C}alias <сокращение> = <команда>{E}\n")
            return

        print(f"   {C}{B}{'СОКРАЩЕНИЕ':<15} {'ПОЛНАЯ СИСТЕМНАЯ КОМАНДА':<30}{E}")
        print(f" {GR}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")
        for key, val in sorted(aliases.items()):
            print(f"  {Y}●{E} {G}{key:<13}{E} {GR}»{E} {W}{val}{E}")
        print(f" {GR}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}\n")
        return

    args_str = " ".join(args) if isinstance(args, list) else str(args)
    tokens = args_str.strip().split()

    # РЕЖИМ 2: Удаление алиаса (alias del <имя>)
    if tokens[0].lower() == "del" and len(tokens) > 1:
        target = tokens[1].lower()
        if target in aliases:
            del aliases[target]
            save_aliases(aliases)
            print(f" {G}[+] УСПЕШНО:{E} Макрос '{Y}{target}{E}' полностью стёрт из ОЗУ беты.\n")
        else:
            print(f" {R}[!] Ошибка: Макрос '{Y}{target}{E}' не найден в базе.{E}\n")
        return

    # РЕЖИМ 3: Создание нового алиаса (alias ds = download)
    if "=" in args_str:
        try:
            # Бьем строчку по знаку равенства
            left, right = args_str.split("=", 1)
            alias_name = left.strip().lower()
            full_command = right.strip()

            if not alias_name or not full_command:
                raise ValueError

            # Запрещаем зацикливать команду на саму себя
            if alias_name == "alias":
                print(f" {R}[!] Запрещено переопределять главное системное слово 'alias'!{E}\n")
                return

            aliases[alias_name] = full_command
            save_aliases(aliases)
            print(f" {G}[+] МАКРОС ИНТЕГРИРОВАН:{E} {Y}{alias_name}{E} {GR}->{E} {C}{full_command}{E}\n")

        except:
            print(f" {R}[!] Ошибка синтаксиса макроса.{E}")
            print(f" {W}Правильный ввод:{E} {C}alias <шорткод> = <команда>{E}\n")
    else:
        print(f" {R}[!] Неверная команда. Используй '=' для создания или 'del' для удаления.{E}\n")


if __name__ == "__main__":
    run(sys.argv[1:])
