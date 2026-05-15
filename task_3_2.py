import multiprocessing
import math
import time
import os


def is_prime(number):
    """
    Перевірка числа на простоту.
    """

    if number < 2:
        return False

    if number == 2:
        return True

    if number % 2 == 0:
        return False

    for i in range(3, int(math.sqrt(number)) + 1, 2):
        if number % i == 0:
            return False

    return True


def worker(start, end, queue):
    """
    Процес шукає прості числа у своєму діапазоні.
    """

    process_id = os.getpid()

    primes = []

    for number in range(start, end):
        if is_prime(number):
            primes.append(number)

    queue.put((process_id, len(primes)))


def main():
    START = 2
    END = 1_000_000

    process_count = 4

    step = (END - START) // process_count

    queue = multiprocessing.Queue()

    processes = []

    start_time = time.perf_counter()

    for i in range(process_count):
        range_start = START + i * step

        if i == process_count - 1:
            range_end = END
        else:
            range_end = range_start + step

        process = multiprocessing.Process(
            target=worker,
            args=(range_start, range_end, queue)
        )

        processes.append(process)

        process.start()

        print(f"[Main] Запущено процес PID={process.pid} "
              f"для діапазону {range_start} - {range_end}")

    total_primes = 0

    statistics = []

    for _ in range(process_count):
        process_id, count = queue.get()

        statistics.append((process_id, count))

        total_primes += count

    for process in processes:
        process.join()

    end_time = time.perf_counter()

    print("\n--- РЕЗУЛЬТАТИ ---")

    print(f"Загальна кількість простих чисел: {total_primes}")

    print("\nСтатистика процесів:")

    for process_id, count in statistics:
        print(f"Процес PID={process_id} знайшов {count} простих чисел")

    real_time = end_time - start_time

    theoretical_time = real_time * process_count

    print(f"\nРеальний час роботи кластера: {real_time:.2f} сек.")
    print(f"Теоретичний час одного процесу: {theoretical_time:.2f} сек.")

    # Висновок:
    # multiprocessing дозволяє використовувати декілька ядер CPU.
    # Кожен процес працює незалежно.
    # Це значно пришвидшує CPU-bound задачі.


if __name__ == "__main__":
    main()