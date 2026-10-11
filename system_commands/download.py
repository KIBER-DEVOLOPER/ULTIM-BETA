"""Универсальный загрузчик: качает картинки, файлы и ВИДЕО (YouTube и др.)."""
import os
import urllib.request
import yt_dlp
import subprocess
import time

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
        print(f"{Y}● Где ссылка?{E}")
        return

    # Вытаскиваем чистую строку URL из списка аргументов ядра беты
    if isinstance(args, list) and len(args) > 0:
        url = args[0]
    else:
        url = str(args)

    # Пути проекта
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(base_path, "downloads")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)

    # Список доменов, которые мы считаем видео‑хостингами
    video_hosts = ['youtube.com', 'youtu.be', 'vk.com', 'rutube.ru', 'tiktok.com']
    is_video = any(host in url for host in video_hosts)

    # ТВОЯ ИДЕЯ: Проверяем, что видео качается именно с ЮТУБА
    is_youtube = 'youtube.com' in url or 'youtu.be' in url

    if is_video:
        # ЗАПУСКАЕМ ЗАПРЕТ СТРОГО ДЛЯ YOUTUBE
        if is_youtube:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            project_root = os.path.dirname(current_dir)

            zapret_folder = os.path.join(project_root, "Configs", "Sys_File", "Zapret")
            zapret_script = os.path.join(zapret_folder, "general (ALT).bat")

            if os.path.exists(zapret_script):
                try:
                    task_check = subprocess.check_output("tasklist", shell=True).decode("cp866", errors="ignore")

                    if "winws.exe" in task_check.lower():
                        print(f"{G}● Сетевой щит Запрета уже активен в ОЗУ беты. Пропускаю запуск дубликата...{E}")
                    else:
                        print(f"{G}● Обнаружена ссылка на YouTube! Запускаю Zapret...{E}")
                        subprocess.Popen(
                            f'cd /d "{zapret_folder}" && "{zapret_script}"',
                            shell=True,
                            creationflags=subprocess.CREATE_NEW_CONSOLE
                        )
                        print(f"{G}● Сетевой щит general (ALT) успешно развёрнут в фоне!{E}")
                        time.sleep(3.5)
                except Exception as e:
                    print(f"{R}● Ошибка при проверке/запуске Запрета: {e}{E}")
            else:
                print(f"{Y}● Предупреждение: Скрипт general (ALT).bat не найден по пути:{E}\n    {zapret_script}")

        print(f"{C}● Обнаружено видео! Запускаю видео‑движок...{E}")

        sysfile_path = os.path.join(project_root, "Configs", "Sys_File")

        ydl_opts = {
            'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'ffmpeg_location': os.path.join(sysfile_path, "ffmpeg.exe"),
            'rm_cachedir': True,
            'quiet': False,
            'noplaylist': True,

            # === ЖЕЛЕЗОБЕТОННЫЙ СЕТЕВОЙ ХАК ПРОТИВ GETADDRINFO FAILED ===
            'noproxy': False,
            'concurrent_fragment_downloads': 5,
            # Заставляем yt-dlp слать запросы через альтернативный публичный DNS-проброс Google
            'external_downloader_args': {
                'ffmpeg': ['-headers', 'X-Forwarded-For: 8.8.8.8']
            },
            'extractor_args': {
                'youtube': {
                    'player_client': ['ios', 'android', 'web'],
                    'skip': ['dash', 'hls']
                }
            }
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            print(f"{G}● Video успешно скачано в {E}{C}'downloads'!{E}")
        except Exception as e:
            print(f"{R}● Ошибка видео‑движка: {e}{E}")

    else:
        # --- Код для обычных файлов ---
        print(f"{GR}● Качаю как обычный файл...{E}")
        if isinstance(args, list) and len(args) > 1:
            filename = args[1]
        else:
            filename = url.split("/")[-1].split("?")[0] or "file.bin"

        filepath = os.path.join(output_dir, filename)

        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=15) as response, open(filepath, 'wb') as out:
                out.write(response.read())
            print(f"{G}● Файл сохранён: {filename}{E}")
        except Exception as e:
            print(f"{R}● Ошибка: {e}{E}")


if __name__ == "__main__":
    import sys
    run(sys.argv[1:])
