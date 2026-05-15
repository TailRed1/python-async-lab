import asyncio
import random
import time


async def producer(queue, consumers_count):

    for i in range(1, 21):
        message = f"Log message №{i}"

        await queue.put(message)

        print(f"[Producer] Створено: {message}")

        await asyncio.sleep(random.uniform(0.1, 0.3))

    print("[Producer] Завершив генерацію повідомлень.")

    for _ in range(consumers_count):
        await queue.put(None)


async def consumer(queue, name, statistics):
    processed_count = 0

    while True:
        message = await queue.get()

        if message is None:
            print(f"[{name}] Отримано сигнал завершення.")
            queue.task_done()
            break

        print(f"[{name}] Обробляє: {message}")

        await asyncio.sleep(0.5)

        processed_count += 1

        print(f"[{name}] Завершив обробку: {message}")

        queue.task_done()

    statistics[name] = processed_count
    print(f"[{name}] Завершив роботу. Оброблено повідомлень: {processed_count}")


async def main():
    queue = asyncio.Queue()
    consumers_count = 2
    statistics = {}

    start_time = time.perf_counter()

    producer_task = asyncio.create_task(
        producer(queue, consumers_count)
    )

    consumer_tasks = [
        asyncio.create_task(consumer(queue, "Consumer_1", statistics)),
        asyncio.create_task(consumer(queue, "Consumer_2", statistics))
    ]

    await producer_task
    await queue.join()

    await asyncio.gather(*consumer_tasks)

    end_time = time.perf_counter()

    print("\n--- РЕЗУЛЬТАТИ ---")
    print(f"Загальний час роботи: {end_time - start_time:.2f} секунд")

    for consumer_name, count in statistics.items():
        print(f"{consumer_name}: оброблено {count} повідомлень")


if __name__ == "__main__":
    asyncio.run(main())