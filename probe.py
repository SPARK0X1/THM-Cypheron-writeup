import os
import urllib.request
import urllib.error

host = input("Target IP (default 10.129.128.248): ").strip()
if host == "":
    host = "10.129.128.248"

file_name = input("Path to the .pt file: ").strip()

if not os.path.isfile(file_name):
    print("File not found")
    raise SystemExit

boundary = "----CypheronUploadBoundary"
name = os.path.basename(file_name)

with open(file_name, "rb") as f:
    file_data = f.read()

body = b"--" + boundary.encode() + b"\r\n"
body += b'Content-Disposition: form-data; name="artifact"; filename="' + name.encode() + b'"\r\n'
body += b"Content-Type: application/octet-stream\r\n\r\n"
body += file_data
body += b"\r\n--" + boundary.encode() + b"--\r\n"

url = "http://" + host + ":8000/vendor/push"
request = urllib.request.Request(url, data=body)
request.add_header("Content-Type", "multipart/form-data; boundary=" + boundary)

try:
    response = urllib.request.urlopen(request, timeout=30)
    print(response.status)
    print(response.read().decode(errors="replace"))
except urllib.error.HTTPError as e:
    print("HTTP:", e.code)
    print(e.read().decode(errors="replace"))
except Exception as e:
    print("Error:", e)
