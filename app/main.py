import logging
import os

from fastapi import FastAPI, UploadFile
from magika import Magika

from app.response.mime_response import MimeResponse
from app.response.status_response import StatusResponse
from app.settings import Settings

settings = Settings(
	float(os.environ.get(Settings.threshold_id, 0.9)),
	int(os.environ.get(Settings.buffer_size_id, 16000)),
	int(os.environ.get(Settings.memory_limit_id, 250000)),
)

logger = logging.getLogger("uvicorn.error")

app = FastAPI()
m = Magika()


@app.get("/ready")
def get_status() -> StatusResponse:
	return StatusResponse()


@app.post("/mime")
def create_upload_file(ufile: UploadFile) -> MimeResponse:
	file = ufile.file
	data = bytes()
	res = None

	while True:
		current = file.read(settings.buffer_size)
		if not current:
			break

		if len(data) + len(current) > settings.memory_limit:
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
		status = True if res.score > settings.threshold else False
		return MimeResponse(
			status, res.output.is_text, res.output.description, res.output.mime_type, res.score
		)
	else:
		return MimeResponse(False, False, "unknown", "n/a", -1.0)
