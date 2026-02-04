import base64
import json

def decode_part(part):
    padding = "=" * (-len(part) % 4)
    return json.loads(base64.urlsafe_b64decode(part + padding))

def parse_jwt(token):
    header, payload, signature = token.split(".")
    return decode_part(header), decode_part(payload), signature
