"""Автоматический расчет расстояния до целевого IP-адреса через онлайн-локацию."""

import math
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


def run(args):
    if not args:
        print(f"  {R}[!] Ошибка: Укажите IP-адрес цели. Пример: ipdist 8.8.8.8{E}")
        return
    target_ip = args[0]
    print(f"  {Y}[●] Получение гео-данных для тебя и цели...{E}")
    try:
        # 1.txt. Получаем координаты твоего текущего внешнего IP
        my_resp = requests.get("http://ip-api.com/json/", timeout=5).json() # Если без IP - сервис определяет тебя
        if my_resp.get("status") != "success":
            print(f"  {R}[!] Ошибка: Не удалось определить твои координаты.{E}")
            return
        lat1, lon1 = my_resp["lat"], my_resp["lon"]
        my_city = my_resp.get("city", "Твой город")
        # 2. Получаем координаты удаленного IP
        target_resp = requests.get(f"http://ip-api.com/json/{target_ip}", timeout=5).json()
        if target_resp.get("status") != "success":
            print(f"  {R}[!] Ошибка: Не удалось получить данные для IP {target_ip}.{E}")
            return
        lat2, lon2 = target_resp["lat"], target_resp["lon"]
        target_city = target_resp.get("city", "Неизвестный город")
        # Выводим города для наглядности
        print(f"   {G}●{E} Маршрут: {B}{my_city}{E} {GR}»{E} {B}{target_city}{E}")
        # 3. Вызываем расчет (код расчета в Части 2)
        _calculate_and_print(lat1, lon1, lat2, lon2)
    except Exception as e:
        print(f"  {R}[!] Ошибка сети при запросе координат: {e}{E}")


def _calculate_and_print(lat1, lon1, lat2, lon2):
    """Внутренний математический расчет по формуле гаверсинусов"""
    # Переводим градусы в радианы
    r_lat1, r_lon1, r_lat2, r_lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    # Формула гаверсинусов
    dlat = r_lat2 - r_lat1
    dlon = r_lon2 - r_lon1
    a = math.sin(dlat / 2) ** 2 + math.cos(r_lat1) * math.cos(r_lat2) * math.sin(dlon / 2) ** 2
    c = 2 * math.asin(math.sqrt(a))
    distance = c * 6371
    print(f"   {G}●{E} {B}Дистанция до цели{E} {GR}»{E} {G}{distance:.2f} км{E}")
