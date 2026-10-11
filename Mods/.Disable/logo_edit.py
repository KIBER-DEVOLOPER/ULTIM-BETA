# Mods/custom_theme.py
"""Автономный загрузчик тем с авто-выводом при старте ядра"""
import sys
import os

# Цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m')


def init(ultim):
    """Этот блок ядро ULTIM BETA выполняет автоматически при самом старте"""

    # ⚡ НОВЫЙ ИДЕАЛЬНО ОТЦЕНТРОВАННЫЙ ASCII-АРТ ДЛЯ "NEXUS"
    my_new_logo = f"""{C}{B}
                                 _  _  ____  _  _  _  _  ____ 
                                ( \( )(  __)( \/ )( )( )(  __)
                                 )  (  ) _)  )  (  )()(  ) _) 
                                (_)\_)(____)(_/\_) \___/(____)
                        {E}{P}{B}━━━━━━━━━━━━━ {Y}EDITION: NEXUS CORE{P} ━━━━━━━━━━━━━{E}"""

    # 1.txt. Сохраняем тему в оперативку для будущих очисток через cls
    sys.custom_logo_buffer = my_new_logo
    os.system('cls' if os.name == 'nt' else 'clear')
    print(my_new_logo)

    # Твоя фирменная инфо-строка, под которую выровнен логотип
    print(
        f"              {K}STATUS: {G}● ENABLED{E} {K}|{E} {L}VERSION: {C}1.8{E} {K}|{E} {L}<Create code a in good time>{E}\n")

    # 3. ХАК ПАМЯТИ: Блокируем вывод оригинального логотипа ULTIM BETA
    original_print = print
    sys.ultim_print_counter = 0

    def silent_print(*args, **kwargs):
        # Пропускаем ровно 2 стандартных принта (баннер ядра и инфо-строку ядра)
        if sys.ultim_print_counter < 2:
            sys.ultim_print_counter += 1
            return
        original_print(*args, **kwargs)

    import builtins
    builtins.print = silent_print
    import threading

    def restore_print():
        builtins.print = original_print

    threading.Timer(0.1, restore_print).start()


def run(args):
    """Этот блок нужен для поддержки interfaces команд"""
    pass
