import json

from .testdata import TestData

name = "file.md"
description = "description"
mime = "mime"
is_text = True
score = 0.99


def test_init():
	td = TestData(name, description, mime, is_text, score)
	verify(td)


def test_from_json():
	j = json.loads(
		'{"name":"name","description":"description","mime_type":"mime","is_text":true,"score":0.99}'
	)
	td = TestData.from_json("file.md", j)
	verify(td)


def test_fulfills():
	td = TestData(name, description, mime, is_text, score)
	assert td.fulfills(td)
	assert td.fulfills(TestData(name, description, mime, is_text, 0.98))
	assert td.fulfills(TestData(name, description, mime, is_text, 0.99))
	assert not td.fulfills(TestData(name, description, mime, is_text, 0.999))
	assert not td.fulfills(TestData("holla", description, mime, is_text, score))
	assert not td.fulfills(TestData(name, "holla", mime, is_text, score))
	assert not td.fulfills(TestData(name, description, "holla", is_text, score))
	assert not td.fulfills(TestData(name, description, mime, False, score))


def verify(td: TestData):
	assert name == td.name
	assert description == td.description
	assert mime == td.mime_type
	assert is_text == td.is_text
	assert score == td.score
