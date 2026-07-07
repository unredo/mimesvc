import pytest

from .settings import Settings


def test_negative_init():
	data = [(-0.1, 100, 100), (0.9, -1, 100), (0.9, 100, -1)]
	for d in data:
		with pytest.raises(ValueError, match=r".*negative.*"):
			Settings(d[0], d[1], d[2])


def test_print():
	s = Settings(0.8, 1000, 16000)
	assert Settings.__repr__(s) == "Settings(0.8, 1000, 16000)"
