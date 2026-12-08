"""Decode a JWT's header and payload. It does NOT verify the signature."""
import base64
import json
import sys
import time


def b64url_decode(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def decode(token):
    parts = token.strip().split(".")
    if len(parts) != 3:
        raise ValueError("a JWT has three dot-separated parts")
    return json.loads(b64url_decode(parts[0])), json.loads(b64url_decode(parts[1]))


if __name__ == "__main__":
    tok = sys.argv[1] if len(sys.argv) > 1 else sys.stdin.read()
    head, body = decode(tok)
    print(json.dumps({"header": head, "payload": body}, indent=2))
    for k in ("iat", "nbf", "exp"):
        if isinstance(body.get(k), (int, float)):
            print(f"{k}: {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(body[k]))}")
    if isinstance(body.get("exp"), (int, float)) and body["exp"] < time.time():
        print("expired")
    print("note: signature not verified")
