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
    return {"status": "ok"}


@app.post("/uploadfile")
def create_upload_file(ufile: UploadFile):
    data = bytes()
    res = None
    file = ufile.file

    while True:
        current = file.read(48)
        if not current:
            break

        data += current
        res = m.identify_bytes(data)
        if res.ok:
            if res.score > 0.7:
                break
        else:
            logger.error(f"Error: {res.status}")

    file.close()

    if res and res.ok:
        return {"description": res.output.description, "MIME": res.output.mime_type}
    else:
        return {"description": "unknown", "MIME": "none"}


# MagikaResult(
#        path=-,
#         status=ok,
#         prediction=MagikaPrediction(
#             dl=ContentTypeInfo(
#                 label=javascript,
#                 mime_type='application/javascript',
#                 group='code',
#                 description='JavaScript source',
#                 extensions=['js', 'mjs', 'cjs'],
#                 is_text=True
#             ),
#             output=ContentTypeInfo(
#                 label=txt,
#                 mime_type='text/plain',
#                 group='text',
#                 description='Generic text document',
#                 extensions=['txt'],
#                 is_text=True
#             ),
#             score=0.32020658254623413,
#             overwrite_reason=<OverwriteReason.LOW_CONFIDENCE:'low_confidence'>
#     )
# )
