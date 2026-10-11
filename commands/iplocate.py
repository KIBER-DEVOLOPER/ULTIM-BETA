"""Слежка по IP. Использование: iplocate 8.8.8.8"""
import requests
import urllib3

# Отключаем предупреждения
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Твои фирменные цвета
C, G, Y, E, B, R, GR, K, P, L, W = (
    '\033[96m', '\033[92m', '\033[93m', '\033[0m', '\033[1m', '\033[91m',
    '\033[90m', '\033[95m', '\033[94m', '\033[33m', '\033[37m'
)


def run(args):
    # Чистим ввод от лишних символов
    ip = str(args).replace("[", "").replace("]", "").replace("'", "").strip()
    print(f"\n {Y}●{E} Анализ цели: {C}{ip if ip else 'Локальный хост'}{E}...")

    try:
        url = f"https://ipwho.is/{ip}?lang=ru"
        response = requests.get(url, timeout=10, verify=False)
        data = response.json()

        if data.get('success'):
            # Извлекаем вложенные данные для удобства
            conn = data.get('connection', {})
            sec = data.get('security', {})
            tz = data.get('timezone', {})

            print(f" {P}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}")

            # Основная география
            flag = data.get('flag', {}).get('emoji', '🌍')
            print(f"  {G}●{E} {B}Локация:{E}    {W}{data.get('country')} {flag} ({data.get('region')}){E}")
            print(f"  {G}●{E} {B}Город:{E}      {W}{data.get('city')} (Index: {data.get('postal', '???')}){E}")

            # Провайдер и сеть
            print(f"  {G}●{E} {B}Провайдер:{E}  {W}{conn.get('isp')}{E}")
            print(f"  {G}●{E} {B}Тип сети:{E}   {W}{conn.get('type', 'Unknown')}{E}")

            # Координаты и время
            lat, lon = data.get('latitude'), data.get('longitude')
            print(f"  {G}●{E} {B}Координаты:{E}  {Y}{lat}, {lon}{E}")
            print(f"  {G}●{E} {B}Карты:{E}       {L}https://google.com/{lat},{lon}{E}")
            print(f"  {G}●{E} {B}Время:{E}       {W}{tz.get('utc', '???')} ({tz.get('id', '???')}){E}")

            # Безопасность (VPN/Proxy/Tor)
            is_vpn = sec.get('proxy') or sec.get('vpn') or sec.get('tor')
            status_sec = f"{R}ОБНАРУЖЕН (Шифруется){E}" if is_vpn else f"{G}Чисто (Прямое соединение){E}"
            print(f"  {G}●{E} {B}Анонимайзер:{E} {status_sec}")

            print(f" {P}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{E}\n")
        else:
            print(f" {R}●{E} {Y}Ошибка API: {data.get('message', 'Неизвестно')}{E}")

    except Exception as e:
        print(f" {R}●{E} {R}КРИТИЧЕСКИЙ СБОЙ:{E} {W}{str(e)[:100]}{E}")


if __name__ == "__main__":
    run(["8.8.8.8"])
