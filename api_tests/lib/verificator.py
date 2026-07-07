import logging as lg
from dataclasses import dataclass
from typing import Any

from .testdata import TestData


@dataclass
class Verificator:
	_props = ["name", "mime_type", "is_text", "description", "score"]
	_prop_width = max([len(i) for i in _props]) + 3

	id: int
	status: int
	test_data: TestData
	result_json: Any

	def verify(self) -> bool:
		"""
		Check the result status and actual JSON result against the expected results (test_data). In case something is wrong, log a message when the status is wrong or a table showing expected versus actual results.
		"""
		file_name = self.test_data.name

		if self.status != 200:
			lg.error(f"Failed ({self.id}, {file_name}): request ended with {self.status}")
			return False
		else:
			result_obj = TestData.from_json(file_name, self.result_json)
			if not result_obj.fulfills(self.test_data):
				prop_width = max(
					self._max_prop_width(self.test_data), self._max_prop_width(result_obj)
				)

				self._log_request_info()
				self._log_header_titles(prop_width)
				self._log_header_line(prop_width)
				self._log_properties(prop_width, result_obj)
				lg.info("\n")
				return False
			return True

	def _log_request_info(self):
		"""
		Log the request id and the file name.
		"""
		lg.info(f"Request: {self.id}, {self.test_data.name}")

	def _log_header_titles(self, prop_width: int):
		"""
		Log the titles (property, exptected, received) of the verification result table.
		"""
		titles = ["property", "expected", "received"]
		title_width = max([len(w) for w in titles])
		spw = self._prop_width
		pw = prop_width

		first = f"{titles[0]}{' ' * (spw - title_width)}\t"
		second = f"{titles[1]}{' ' * (pw - 8)}\t"
		third = f"{titles[2]}{' ' * (pw - 8)}"

		lg.info(f"{first}{second}{third}")

	def _log_header_line(self, prop_width: int):
		"""
		Log horizontal lines to divide titles and property lists.
		"""
		start = f"{'-' * (self._prop_width + 1)}\t"
		others = f"{'-' * (prop_width)}\t"

		lg.info(f"{start}{others}{others}")

	def _log_properties(self, prop_width: int, result_obj: TestData):
		"""
		Log the list of properties for the expected and actual results.
		"""
		for p in self._props:
			prop = p.ljust(self._prop_width, " ")
			first = str(self.test_data[p]).ljust(prop_width, " ")
			second = str(result_obj[p]).ljust(prop_width, " ")

			lg.info(f"{prop}:\t{first}\t{second}")

	def _max_prop_width(self, obj: Any):
		strings = [str(obj[p]) for p in self._props]
		lengths = [len(s) for s in strings]
		return max(lengths)
