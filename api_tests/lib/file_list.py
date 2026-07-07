import json
from pathlib import Path
from typing import List

from .testdata import TestData


def create_file_list(file_path: Path) -> List[TestData]:
	file_list: List[TestData] = []

	with open(file_path) as file:
		list = json.load(file)
		for item in list:
			temp = TestData.from_json(item["name"], item)
			file_list.append(temp)

	return file_list
