import json

from .testdata import TestData
from .verificator import Verificator

id = 100
td = TestData("name", "desc", "mime", True, 0.9)
j = json.loads('{"name":"name","description":"desc","mime_type":"mime","is_text":true,"score":0.9}')


def test_init():
	v = Verificator(id, 200, td, j)
	assert id == v.id
	assert 200 == v.status
	assert td == v.test_data
	assert j == v.result_json


def test_verify_status():
	v_good = Verificator(id, 200, td, j)
	v_bad = Verificator(id, 404, td, j)
	assert v_good.verify()
	assert not v_bad.verify()
