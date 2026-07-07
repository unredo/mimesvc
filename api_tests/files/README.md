# Test File Folder

## Instructions

Put files which should be sent to the server in this directory. Add each file to the `list.json` file. The test `main.py` will send each file to the server and check the response JSON. The actual received score needs to be equal or higher to the give score in `list.json`.

Note: the HTTPS certificate will be taken from the Traefik folder. The assumption is that the file ends in ".pem" and does not contain "key" (as opposed to the key file).
