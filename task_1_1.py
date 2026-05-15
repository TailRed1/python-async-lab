import asyncio
import httpx
import time


async def check_resource(client, name, url):
    print(f"--- Перевірка ресурсу {name} почалася ---")

    response = await client.get(url)

    print(f"--- Ресурс {name} перевірено. Статус: {response.status_code} ---")
    return f"Дані від {name}"


async def main():
    url = "https://httpbin.org/delay/1"

    async with httpx.AsyncClient(timeout=10) as client:
        print("\n=== ПОСЛІДОВНА ПЕРЕВІРКА ===")
        start_time = time.perf_counter()

        await check_resource(client, "Server_1", url)
        await check_resource(client, "Server_2", url)
        await check_resource(client, "Server_3", url)

        end_time = time.perf_counter()
        print(f"Час послідовного виконання: {end_time - start_time:.2f} секунд")

        print("\n=== ОДНОЧАСНА ПЕРЕВІРКА ===")
        start_time = time.perf_counter()

        await asyncio.gather(
            check_resource(client, "Server_1", url),
            check_resource(client, "Server_2", url),
            check_resource(client, "Server_3", url)
        )

        end_time = time.perf_counter()
        print(f"Час конкурентного виконання: {end_time - start_time:.2f} секунд")

if __name__ == "__main__":
    asyncio.run(main())