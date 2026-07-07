import asyncio
import logging as lg
import math
import ssl
import threading
from concurrent.futures import ThreadPoolExecutor
from typing import List

import httpx2
import lib.file_list as fl
import lib.testdata as td
import lib.verificator as v
from lib.argv_handler import get_args
from lib.constants import test_file_folder

ctx: ssl.SSLContext


num_threads = 4


async def send_requests(target_url: str, file_list: List[td.TestData], repetitions: int):
	lg.info(f"Started thread: {threading.get_ident()}")

	async with httpx2.AsyncClient() as client:
		for i in range(repetitions):
			for file in file_list:
				with open(test_file_folder.joinpath(file.name), "rb") as f:
					files = {"ufile": f}
					result = await client.post(target_url, files=files)

					v.Verificator(i, result.status_code, file, result.json()).verify()


def send(url: str, list: List[td.TestData], num: int):
	asyncio.run(send_requests(url, list, num))


if __name__ == "__main__":
	format = "%(asctime)s: %(message)s"
	lg.basicConfig(format=format, level=lg.INFO, datefmt="%H:%M:%S")

	args = get_args("main_threads.py")

	file_list = fl.create_file_list(test_file_folder.joinpath("list.json"))

	with ThreadPoolExecutor(max_workers=num_threads) as executor:
		for _ in range(num_threads):
			executor.submit(send, args[0], file_list, math.ceil(args[1] / num_threads))

	lg.info("All requests are done!")
