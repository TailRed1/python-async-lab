import asyncio
import time


def heavy_computation(data):

    print("[Обчислення] Початок важкої операції...")
    time.sleep(5)
    print("[Обчислення] Важку операцію завершено.")

    return data * 2


async def async_monitor():
   
    while True:
        print("[Система] Працюю стабільно, потік не заблоковано...")
        await asyncio.sleep(0.5)


async def main():
    data = 10

    print("\n ПРИКЛАД 1: БЛОКУЮЧИЙ ВИКЛИК ")

    monitor_task = asyncio.create_task(async_monitor())

    result = heavy_computation(data)

    monitor_task.cancel()

    print(f"Результат: {result}")

    await asyncio.sleep(1)

    print("\nПРИКЛАД 2: ВИКЛИК ЧЕРЕЗ asyncio.to_thread")

    monitor_task = asyncio.create_task(async_monitor())

    result = await asyncio.to_thread(heavy_computation, data)

    monitor_task.cancel()

    print(f"Результат: {result}")

if __name__ == "__main__":
    asyncio.run(main())