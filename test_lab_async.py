import unittest
import asyncio
import tempfile
import os

from task_1_2 import recursive_search
from task_2_2 import heavy_computation
from task_3_1 import producer, consumer
from task_3_2 import is_prime


class TestLabAsync(unittest.TestCase):

    def test_is_prime_true(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertTrue(is_prime(17))
        self.assertTrue(is_prime(97))

    def test_is_prime_false(self):
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(10))
        self.assertFalse(is_prime(100))

    def test_heavy_computation(self):
        result = heavy_computation(10)
        self.assertEqual(result, 20)

    def test_recursive_search(self):
        async def run_test():
            with tempfile.TemporaryDirectory() as temp_dir:
                file1 = os.path.join(temp_dir, "test1.log")
                file2 = os.path.join(temp_dir, "test2.txt")
                file3 = os.path.join(temp_dir, "test3.log")

                open(file1, "w").close()
                open(file2, "w").close()
                open(file3, "w").close()

                stop_event = asyncio.Event()
                results = []

                await recursive_search(temp_dir, ".log", stop_event, results)

                self.assertEqual(len(results), 2)
                self.assertTrue(any("test1.log" in path for path in results))
                self.assertTrue(any("test3.log" in path for path in results))

        asyncio.run(run_test())

    def test_producer_consumer(self):
        async def run_test():
            queue = asyncio.Queue()
            statistics = {}
            consumers_count = 2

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

            total_processed = sum(statistics.values())

            self.assertEqual(total_processed, 20)
            self.assertIn("Consumer_1", statistics)
            self.assertIn("Consumer_2", statistics)

        asyncio.run(run_test())


if __name__ == "__main__":
    unittest.main()