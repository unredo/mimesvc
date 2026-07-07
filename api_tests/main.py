import asyncio
import logging as lg
from typing import List

import lib.file_list as fl
import lib.testdata as td
from aiohttp import ClientSession
from lib.argv_handler import get_args
from lib.constants import test_file_folder
from lib.verificator import Verificator


async def send_requests(target_url: str, count: int, list: List[td.TestData]):
	async with ClientSession() as session:
		for file in list:
			with open(test_file_folder.joinpath(file.name), "rb") as f:
				files = {"ufile": f}
				async with session.post(target_url, data=files, ssl=False) as resp:
					json = await resp.json()
					Verificator(count, resp.status, file, json).verify()


if __name__ == "__main__":
	format = "%(asctime)s: %(message)s"
	lg.basicConfig(format=format, level=lg.INFO, datefmt="%H:%M:%S")

	args = get_args("main.py")

	file_list = fl.create_file_list(test_file_folder.joinpath("list.json"))

	for i in range(args[1]):
		asyncio.run(send_requests(args[0], i, file_list))

	lg.info("All requests are done!")
