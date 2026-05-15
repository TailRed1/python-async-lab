import asyncio
import httpx
import time


async def fetch_without_semaphore(client, url, number):
    print(f"[Без семафора] Запит {number} почався")

    response = await client.get(url)

    print(f"[Без семафора] Запит {number} завершився. Статус: {response.status_code}")
    return response.status_code


async def fetch_with_semaphore(client, url, number, semaphore):
    async with semaphore:
        print(f"[Семафор] Запит {number} почався")

        response = await client.get(url)

        print(f"[Семафор] Запит {number} завершився. Статус: {response.status_code}")
        return response.status_code


async def main():
    urls = ["https://httpbin.org/delay/1" for _ in range(10)]

    async with httpx.AsyncClient(timeout=20) as client:
        print("\n=== ВИКОНАННЯ БЕЗ СЕМАФОРА ===")
        start_time = time.perf_counter()

        await asyncio.gather(
            *[
                fetch_without_semaphore(client, url, i + 1)
                for i, url in enumerate(urls)
            ]
        )

        end_time = time.perf_counter()
        print(f"Час без семафора: {end_time - start_time:.2f} секунд")

        print("\n=== ВИКОНАННЯ З СЕМАФОРОМ ===")
        semaphore = asyncio.Semaphore(3)

        start_time = time.perf_counter()

        await asyncio.gather(
            *[
                fetch_with_semaphore(client, url, i + 1, semaphore)
                for i, url in enumerate(urls)
            ]
        )

        end_time = time.perf_counter()
        print(f"Час із семафором: {end_time - start_time:.2f} секунд")

if __name__ == "__main__":
    asyncio.run(main())