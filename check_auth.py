import json
import urllib.request
import urllib.error

host = input("Target IP (default 10.130.154.72): ").strip()
if host == "":
    host = "10.130.154.72"

token = open("n8n.jwt").read().strip()
url = "http://" + host + ":5678/rest/workflows"
request = urllib.request.Request(url)
request.add_header("Cookie", "n8n-auth=" + token)

try:
    response = urllib.request.urlopen(request, timeout=20)
    data = json.loads(response.read().decode())
    print("HTTP:", response.status)
    print("Workflow count:", data.get("count"))
except urllib.error.HTTPError as e:
    print("HTTP:", e.code)
    print(e.read().decode(errors="replace"))
except Exception as e:
    print("Error:", e)
