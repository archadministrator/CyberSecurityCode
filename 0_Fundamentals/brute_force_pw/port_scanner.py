import socket
import asyncio
import requests


TARGET = "127.0.0.1"

ports = [
    5500
]

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(1)
for port in ports:
    result = sock.connect_ex((TARGET, port))
    if result == 0:
        response = requests.get(
            {}
        )