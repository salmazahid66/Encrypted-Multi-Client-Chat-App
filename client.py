import socket
import threading
from Crypto.Cipher import AES
import base64

# AES setup
key = b'ThisIsA16ByteKey'
cipher = AES.new(key, AES.MODE_ECB)

def encrypt(msg):
    msg = msg + (16 - len(msg) % 16) * ' '
    return base64.b64encode(cipher.encrypt(msg.encode())).decode()

def decrypt(msg):
    decoded = base64.b64decode(msg)
    return cipher.decrypt(decoded).decode().rstrip()

nickname = input("Choose your nickname: ")
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5555))

def receive():
    while True:
        try:
            msg = client.recv(1024).decode()
            if msg == "NICK":
                client.send(nickname.encode())
            elif msg.startswith("ONLINE_USERS:"):
                users = msg.replace("ONLINE_USERS:", "").split(",")
                print("🟢 Online users:", users)
            else:
                print(msg)
        except:
            print("Connection lost!")
            client.close()
            break

def write():
    while True:
        message = input('')
        message_encrypted = encrypt(f"{nickname}: {message}")
        client.send(message_encrypted.encode())

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()