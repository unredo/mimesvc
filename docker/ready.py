import urllib.request

url = urllib.request.urlopen("http://localhost:8000/ready")

if url.status == 200:
	exit(0)

exit(1)
