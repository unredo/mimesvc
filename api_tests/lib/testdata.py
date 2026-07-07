from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class TestData:
	__test__ = False

	name: str
	description: str
	mime_type: str
	is_text: bool
	score: float

	@classmethod
	def from_json(cls, name: str, json_obj: Any):
		"""
		Create a new TestData object from a JSON response object.
		"""
		return TestData(
			name,
			json_obj["description"],
			json_obj["mime_type"],
			json_obj["is_text"],
			json_obj["score"],
		)

	def fulfills(self: TestData, other: TestData) -> bool:
		"""
		Check whether name, description, mime_type and is_text are equal
		and score is more or equal compared to the expected values.
		"""
		return (
			self.name == other.name
			and self.description == other.description
			and self.mime_type == other.mime_type
			and self.is_text == other.is_text
			and self.score >= other.score
		)

	def __getitem__(self, id: str):
		return object.__getattribute__(self, id)
