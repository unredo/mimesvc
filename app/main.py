import logging
import os

from fastapi import FastAPI, UploadFile
from magika import Magika

from app.mime_response import MimeResponse
from app.settings import Settings
from app.status_response import StatusResponse

settings = Settings(
	int(os.environ.get(Settings.threshold_id, 80)),
	int(os.environ.get(Settings.buffer_size_id, 1024)),
)

logger = logging.getLogger("uvicorn.error")

app = FastAPI()
m = Magika()


@app.get("/ready")
def get_status():
	return StatusResponse()


@app.post("/mime")
def create_upload_file(ufile: UploadFile):
	file = ufile.file
	data = bytes()
	res = None

	while True:
		current = file.read(settings.buffer_size)
		if not current:
			break

		data += current
		res = m.identify_bytes(data)
		if res.ok:
			if res.score > settings.threshold:
				break
		else:
			logger.error(f"Error: {res.status}")

	file.close()

	if res and res.ok:
		return MimeResponse(
			True, res.output.is_text, res.output.description, res.output.mime_type, res.score
		)
	else:
		return MimeResponse(False, False, "unknown", "n/a", -1.0)
