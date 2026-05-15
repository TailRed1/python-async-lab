import asyncio
import os
import time


async def recursive_search(path, extension, stop_event, results):
    print(f"[Пошук] Розпочато сканування: {path}")

    checked_files = 0

    for root, dirs, files in os.walk(path):
        if stop_event.is_set():
            print("[Пошук] Отримано сигнал зупинки. Перериваємося...")
            break

        for file in files:
            if stop_event.is_set():
                print("[Пошук] Отримано сигнал зупинки. Перериваємося...")
                break

            checked_files += 1

            if file.endswith(extension):
                full_path = os.path.join(root, file)
                results.append(full_path)

            if checked_files % 10 == 0:
                print(f"[Пошук] Перевірено файлів: {checked_files}, знайдено: {len(results)}")

            await asyncio.sleep(0)


async def user_control(stop_event):
    while not stop_event.is_set():
        command = await asyncio.to_thread(input, "Введіть 'stop' для зупинки пошуку: ")

        if command.strip().lower() == "stop":
            stop_event.set()
            print("[Користувач] Пошук буде зупинено.")
            break


async def main():
    stop_event = asyncio.Event()
    found_files = []

    search_path = os.path.expanduser("~")
    extension = ".log"

    start_time = time.perf_counter()

    search_task = asyncio.create_task(
        recursive_search(search_path, extension, stop_event, found_files)
    )

    control_task = asyncio.create_task(
        user_control(stop_event)
    )

    await search_task

    if not control_task.done():
        control_task.cancel()

    end_time = time.perf_counter()

    print("\nРЕЗУЛЬТАТИ")
    print(f"Знайдено файлів: {len(found_files)}")
    print(f"Час роботи: {end_time - start_time:.2f} сек.")

    print("\nПерші 5 знайдених файлів:")
    for file in found_files[:5]:
        print(file)


if __name__ == "__main__":
    asyncio.run(main())