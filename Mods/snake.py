"""Консольная игра Змейка. Управление стрелочками. Использование: snake"""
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

# Размеры игрового поля
WIDTH = 30
HEIGHT = 15


def save_coins_to_config(earned_coins):
    """Официальная интеграция Змейки в экономику NEXUS CORE через sys-апи"""
    try:
        import sys
        import json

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

        return True, "напрямую в clicker_save.json"
    except Exception as e:
        return False, ""


def run(args):
    # Начальные настройки змейки
    snake = [[5, 7], [5, 6], [5, 5]]
    direction = 'RIGHT'

    # Спавн первой еды
    food = [random.randint(1, HEIGHT-2), random.randint(1, WIDTH-2)]
    score = 0
    game_over = False

    print("\033[?25l", end="")
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"\n {P}{B}=== ULTIM SNAKE GAME ==={E}")
    print(f" {C}● Управление:{E} {W}Стрелочки клавиатуры{E} | {R}Выход: Q или Esc{E}")
    time.sleep(1.5)

    while not game_over:
        # 1. Перехват нажатий
        if msvcrt.kbhit():
            key = msvcrt.getch()
            if key in [b'\x00', b'\xe0']:
                key = msvcrt.getch()
                if key == b'H' and direction != 'DOWN': direction = 'UP'
                elif key == b'P' and direction != 'UP': direction = 'DOWN'
                elif key == b'K' and direction != 'RIGHT': direction = 'LEFT'
                elif key == b'M' and direction != 'LEFT': direction = 'RIGHT'
            elif key in [b'q', b'Q', b'\x1b']:
                break

        # 2. Движение
        head_y, head_x = snake[0]
        if direction == 'UP': head_y -= 1
        elif direction == 'DOWN': head_y += 1
        elif direction == 'LEFT': head_x -= 1
        elif direction == 'RIGHT': head_x += 1

        new_head = [head_y, head_x]

        # 3. Столкновения
        if (head_y <= 0 or head_y >= HEIGHT - 1 or
                head_x <= 0 or head_x >= WIDTH - 1 or
                new_head in snake):
            game_over = True
            continue

        snake.insert(0, new_head)

        # 4. Еда
        if new_head == food:
            score += 10
            while True:
                food = [random.randint(1, HEIGHT-2), random.randint(1, WIDTH-2)]
                if food not in snake: break
        else:
            snake.pop()

        # 5. ОТРЕНДЕРИТЬ КАДР (КРУГЛЫЙ МОНОЛИТНЫЙ ФИКС)
        output = "\033[H"
        output += f"\n {B}{P} SCORE: {Y}{score:<5}{E} {GR}┃{E} {B}{W}FIELD: {WIDTH}x{HEIGHT}{E}\n"

        for y in range(HEIGHT):
            line = "  "
            for x in range(WIDTH):
                if y == 0 or y == HEIGHT - 1 or x == 0 or x == WIDTH - 1:
                    line += f"{GR}█{E}"
                elif [y, x] == snake[0]:
                    # Используем крупный закрашенный юникод-круг для головы
                    line += f"{C}⬤{E}"
                elif [y, x] in snake[1:]:
                    # ТРУ-ФИКС КРУЖКОВ: выводим крупный круг, который за счёт своего размера
                    # убирает вертикальные пустые пиксели между строками терминала!
                    line += f"{G}⬤{E}"
                elif [y, x] == food:
                    line += f"{L}★{E}"
                else:
                    line += f"{GR}·{E}"  # Твой прозрачный фон
            output += line + "\n"

        sys.stdout.write(output)
        sys.stdout.flush()

        # Идеальный баланс задержки кадров для плотной склейки круглых звеньев
        base_delay = max(0.05, 0.12 - (score / 1000))
        if direction in ['UP', 'DOWN']:
            # Чуть-чуть ускоряем вертикальный такт, чтобы кружки плавно наплывали друг на друга
            time.sleep(base_delay * 1.35)
        else:
            time.sleep(base_delay)

    # === КОНЕЦ ИГРЫ ===
    u_coins_earned = score // 5
    print("\033[?25h", end="")

    print(f"\n {B}{R} ⚡ GAME OVER ⚡ {E}")
    print(f" {W}Вы набрали:{E} {Y}{score} очков{E}")

    if u_coins_earned > 0:
        print(f" {G}●{E} {W}Синхронизация с фоновыми процессами экономики...{E}")
        success, method = save_coins_to_config(u_coins_earned)
        if success:
            print(f" {G} SUCCESS!{E} {B}{u_coins_earned} U-Coins{E} успешно зачислены {method}!")
        else:
            print(f" {R}[!] Ошибка синхронизации. Награда утеряна.{E}")

    print(f" {GR}{'─' * 35}{E}\n")


if __name__ == "__main__":
    run([])
