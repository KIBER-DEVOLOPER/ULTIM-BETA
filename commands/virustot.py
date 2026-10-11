"""Проверяет ссылку через VirusTotal на безопасность"""

import requests
import base64
import sys
import time

# Замените на ваш API-ключ VirusTotal
API_KEY = "ffda77c088822f92fb2f3999eed5fed30a32d342dab9d9bcbc5070f439b2f9f8"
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


def slow_print(text, delay=0.002):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def run(args):
    safe_key = API_KEY.strip()

    if not args:
        slow_print(f"{Y}● Ссылку-то дай!{E}")
        return

    url = args
    print(f"{C}● Проверка:{E} {url}")

    # Кодируем URL для VirusTotal API v3 (нужен только для GET-запроса)
    url_str = " ".join(url)  # или ", ".join(url) — в зависимости от формата
    url_id = base64.urlsafe_b64encode(url_str.encode()).decode().strip("=")

    headers = {
        "accept": "application/json",
        "x-apikey": safe_key
    }

    try:
        # Шаг 1.txt: Проверяем, есть ли уже анализ этой ссылки (GET-запрос)
        check_url = f"https://www.virustotal.com/api/v3/urls/{url_id}"
        response = requests.get(check_url, headers=headers, timeout=30)

        if response.status_code == 200:
            # Ссылка уже анализировалась — выводим результаты
            stats = response.json()['data']['attributes']['last_analysis_stats']
            slow_print(f"\n{C}--- РЕЗУЛЬТАТ VIRUSTOTAL ---{E}")
            slow_print(f"{R}● Вредоносных: {stats['malicious']}{E}")
            slow_print(f"{Y}● Подозрительных: {stats['suspicious']}{E}")
            slow_print(f"{G}● Безопасных: {stats['harmless']}{E}")
            slow_print(f"{C}----------------------------{E}")

            if stats['malicious'] > 0:
                slow_print(f"{B}{R}[!!!] ВНИМАНИЕ: ССЫЛКА ОПАСНА!{E}")
            elif stats['suspicious'] > 0:
                slow_print(f"{B}{Y}[!!!] ВНИМАНИЕ: ССЫЛКА ПОДОЗРИТЕЛЬНА!{E}")
            else:
                slow_print(f"{B}{G}[+] ССЫЛКА БЕЗОПАСНА{E}")

        elif response.status_code == 404:
            print("● Ссылка новая. Отправляю на анализ...")
            post_url = "https://www.virustotal.com/api/v3/urls"
            # Миша, берем первый элемент списка и передаем через data
            payload = {"url": url[0]}
            post_res = requests.post(
                post_url,
                data=payload,  # Используем data= для корректной передачи формы
                headers=headers,
                timeout=30
            )
            if post_res.status_code == 200:
                print(f"{G}● Ссылка успешно принята! Подожди минуту и запусти проверку еще раз.{E}")
            else:
                print(f"{R}● Ошибка при отправке: {post_res.status_code} — {post_res.text}{E}")


        else:
            print(f"{R}● Ошибка API: {response.status_code} — {response.text}{E}")

    except requests.exceptions.Timeout:
        print(f"{R}● Ошибка: Истекло время ожидания ответа от VirusTotal.")
    except requests.exceptions.ConnectionError:
        print(f"{R}● Ошибка: Не удалось подключиться к VirusTotal. Проверьте интернет-соединение.")
    except KeyError as e:
        print(f"{R}● Ошибка обработки JSON: отсутствует ключ {e}")
    except Exception as e:
        print(f"{R}● Непредвиденная ошибка: {str(e)}")

if __name__ == "__main__":
    run(sys.argv[1:])
