import base64
import hashlib
import hmac
import json
import time
import getpass

user_id = input("User ID: ").strip()
email = input("Email: ").strip()
password_hash = input("Password hash from the lab database: ").strip()
secret = getpass.getpass("JWT secret from the lab environment: ")

hash_text = email + ":" + password_hash
hash_bytes = hashlib.sha256(hash_text.encode()).digest()
hash_value = base64.b64encode(hash_bytes).decode()[:10]

header = {"alg": "HS256", "typ": "JWT"}
payload = {
    "id": user_id,
    "hash": hash_value,
    "usedMfa": False,
    "iat": int(time.time()),
    "exp": int(time.time()) + 3600
}

def encode_part(data):
    raw = json.dumps(data, separators=(",", ":")).encode()
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")

first = encode_part(header)
second = encode_part(payload)
message = first + "." + second
signature = hmac.new(secret.encode(), message.encode(), hashlib.sha256).digest()
third = base64.urlsafe_b64encode(signature).decode().rstrip("=")
token = message + "." + third

with open("n8n.jwt", "w") as f:
    f.write(token)

print("Saved token to n8n.jwt")
print("Hash field:", hash_value)
print("Do not upload n8n.jwt to GitHub")
