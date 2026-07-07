from pathlib import Path

from .file_list import create_file_list

file_name = "temp.json"
json_str = '[{"name":"name","description":"description","mime_type":"mime","is_text":true,"score":0.99},{"name":"name","description":"description","mime_type":"mime","is_text":false,"score":0.8}]'


def test_list_creation(tmp_path: Path):
	path = tmp_path.joinpath(file_name)
	tmp = open(path, "w")
	tmp.write(json_str)
	tmp.close()

	list = create_file_list(path)

	assert 2 == len(list)

	for i in range(2):
		assert "name" == list[i].name
		assert "description" == list[i].description
		assert "mime" == list[i].mime_type

	assert list[0].is_text
	assert not list[1].is_text
	assert 0.99 == list[0].score
	assert 0.8 == list[1].score
