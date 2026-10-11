"""Консольная игра Тетрис. Использование: tetris"""
import os
import sys
import time
import random
import msvcrt
import json

# Фирменные цвета ULTIM ENGINE
C, G, Y, E, B, R, GR, K, P, L, W, U = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m', '\033[4m'
)


def save_coins_to_config(earned_coins):
    """Официальная безопасная интеграция Тетриса в экономику беты через ОЗУ/sys"""
    try:
        if hasattr(sys, "ultim_clicker_data") and sys.ultim_clicker_data is not None:
            sys.ultim_clicker_data["balance"] += earned_coins
            if hasattr(sys, "ultim_clicker_file") and sys.ultim_clicker_file:
                with open(sys.ultim_clicker_file, "w", encoding="utf-8") as f:
                    json.dump(sys.ultim_clicker_data, f, indent=4, ensure_ascii=False)
            return True, "в глобальный баланс BETA"

        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        save_path = os.path.join(base_dir, "Configs", "clicker_save.json")
        if os.path.exists(save_path):
            with open(save_path, "r", encoding="utf-8") as f:
                save_data = json.load(f)
        else:
            save_data = {"balance": 0, "click_power": 1}
        save_data["balance"] = int(save_data.get("balance", 0)) + earned_coins
        with open(save_path, "w", encoding="utf-8") as f:
            json.dump(save_data, f, indent=4, ensure_ascii=False)
        return True, "в файл clicker_save.json"
    except:
        return False, ""


def run(args):
    W, H = 10, 16  # Классический размер стакана

    # ЖЕЛЕЗОБЕТОННЫЙ ФИКС ДОСКИ: Теперь поле забивается строго чистыми нулями, а не вложенными списками!
    board = [[0] * W for _ in range(H)]

    SHAPES = [
        [[1, 1, 1, 1]],              # I (Палка)
        [[1, 1], [1, 1]],            # O (Квадрат)
        [[1, 1, 1], [0, 1, 0]],      # T (Самолет)
        [[0, 1, 1], [1, 1, 0]],      # Z
        [[1, 1, 0], [0, 1, 1]],      # S
        [[1, 1, 1], [1, 0, 0]]       # L
    ]

    def new_piece():
        return random.choice(SHAPES), 0, W // 2 - 1

    shape, py, px = new_piece()
    score = 0
    game_over = False

    # Скрываем курсор для красоты
    print("\033[?25l", end="")
    os.system('cls')

    last_fall_time = time.perf_counter()
    fall_speed = 0.35

    def check_collision(s, dy, dx):
        for y, row in enumerate(s):
            for x, val in enumerate(row):
                if val:
                    ny, nx = py + y + dy, px + x + dx
                    if nx < 0 or nx >= W or ny >= H: return True
                    if ny >= 0 and board[ny][nx]: return True
        return False

    while not game_over:
        # --- 1. СБОРКА КАДРА ДЛЯ РЕНДЕРА ---
        view = [row[:] for row in board]
        for y, row in enumerate(shape):
            for x, val in enumerate(row):
                if val and py + y >= 0:
                    view[py + y][px + x] = 2

        # Собираем вывод в одну переменную, чтобы избежать мерцания прозрачного фона
        output = "\033[H\n"
        output += f"  {P}{B}┏━━━━━ ULTIM TETRIS ENGINE ━━━━━┓{E}\n"
        output += f"  {W}  Счёт:{E} {Y}{score:<6}{E} {GR}┃{E} {W}Поворот:{E} {C}Пробел{E}  \n"
        output += f"  {GR}┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛{E}\n\n"

        for row in view:
            line = "     " + f"{Y}║{E}"  # Плотная золотая рамка стакана
            for cell in row:
                if cell == 1:
                    line += f"{G}■ {E}"  # Упавшие зафиксированные блоки (Зелёные)
                elif cell == 2:
                    line += f"{C}■ {E}"  # Активная летящая фигура (Циан)
                else:
                    line += "  "       # СОХРАНЯЕМ ПРОЗРАЧНОСТЬ: пустые клетки выводятся двойным пробелом
            line += f"{Y}║{E}"
            output += line + "\n"

        output += "     " + f"{Y}╚" + f"══" * W + f"╝{E}\n"
        output += f"    {GR}Управление: ← →  |  Выход: Q{E}\n"

        sys.stdout.write(output)
        sys.stdout.flush()

        # --- 2. МГНОВЕННЫЙ ОПРОС КЛАВИАТУРЫ ---
        loop_start = time.perf_counter()
        while time.perf_counter() - loop_start < 0.05:
            if msvcrt.kbhit():
                key = msvcrt.getch()
                if key in [b'\x00', b'\xe0']:  # Чтение стрелочек
                    arrow = msvcrt.getch()
                    if arrow == b'K' and not check_collision(shape, 0, -1): px -= 1 # Влево
                    elif arrow == b'M' and not check_collision(shape, 0, 1): px += 1 # Вправо
                    elif arrow == b'P' and not check_collision(shape, 1, 0): py += 1 # Ускорить вниз
                elif key == b' ':  # Поворот фигуры на Пробел
                    rotated = [list(r) for r in list(zip(*shape[::-1]))]
                    if not check_collision(rotated, 0, 0):
                        shape = rotated
                elif key.lower() in [b'q', b'\x1b']:
                    game_over = True
                    break

        # --- 3. ЛОГИКА ГРАВИТАЦИИ ---
        current_time = time.perf_counter()
        if current_time - last_fall_time >= fall_speed:
            last_fall_time = current_time

            if not check_collision(shape, 1, 0):
                py += 1
            else:
                # Фиксируем фигуру
                for y, row in enumerate(shape):
                    for x, val in enumerate(row):
                        if val and py + y >= 0:
                            board[py + y][px + x] = 1

                # Сжигание линий
                new_board = [row for row in board if any(c == 0 for c in row)]
                lines_cleared = H - len(new_board)

                if lines_cleared > 0:
                    score += (lines_cleared * 100) * lines_cleared
                    while len(new_board) < H:
                        new_board.insert(0, [0] * W)
                    board = new_board

                shape, py, px = new_piece()

                if check_collision(shape, 0, 0):
                    game_over = True

    # === ФИНАЛ ИГРЫ ===
    print("\033[?25h", end="")  # Возвращаем курсор

    u_coins_earned = score // 10

    print(f"\n\n   {B}{R} ⚡ GAME OVER ⚡ {E}")
    print(f"   {W}Вы набрали:{E} {Y}{score} очков{E}")

    if u_coins_earned > 0:
        print(f"   {G}●{E} {W}Синхронизация выигрыша с кликером...{E}")
        success, method = save_coins_to_config(u_coins_earned)
        if success:
            print(f"   {G} SUCCESS!{E} {B}{u_coins_earned} U-Coins{E} зачислены {method}!")
        else:
            print(f"   {R}[!] Ошибка синхронизации банка.{E}")
    print(f"   {GR}{'─' * 38}{E}\n")


if __name__ == "__main__":
    run([])
