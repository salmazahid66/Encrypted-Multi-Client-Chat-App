import socket
import threading
from Crypto.Cipher import AES
import base64

# AES setup
key = b'ThisIsA16ByteKey'  # Must be 16 bytes
cipher = AES.new(key, AES.MODE_ECB)

def encrypt(msg):
    msg = msg + (16 - len(msg) % 16) * ' '
    return base64.b64encode(cipher.encrypt(msg.encode())).decode()

def decrypt(msg):
    decoded = base64.b64decode(msg)
    return cipher.decrypt(decoded).decode().rstrip()

# Server setup
host = '127.0.0.1'
port = 5555
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

clients = []
nicknames = []

# Broadcast message to all clients or private
def broadcast(message, target=None):
    if target:
        for i, nick in enumerate(nicknames):
            if nick == target:
                clients[i].send(message.encode())
    else:
        for client in clients:
            client.send(message.encode())

# Send online users list to all clients
def send_online_users():
    users_list = "ONLINE_USERS:" + ",".join(nicknames)
    broadcast(users_list)

# Handle individual client
def handle(client):
    while True:
        try:
            msg = client.recv(1024).decode()
            decrypted_msg = decrypt(msg)

            # Private message check
            if decrypted_msg.startswith("@"):
                parts = decrypted_msg.split(" ", 1)
                target = parts[0][1:]
                if target in nicknames:
                    broadcast(f"[Private] {decrypted_msg}", target=target)
                else:
                    client.send(f"User {target} not found.".encode())
            elif decrypted_msg == "/users":
                send_online_users()
            else:
                broadcast(decrypted_msg)
                # Save to chat history
                with open("chat_history.txt", "a") as f:
                    f.write(decrypted_msg + "\n")
        except:
            index = clients.index(client)
            nickname = nicknames[index]
            clients.remove(client)
            nicknames.remove(nickname)
            client.close()
            broadcast(f"{nickname} left the chat!")
            send_online_users()
            break

# Receive new clients
def receive():
    print("Server running...")
    while True:
        client, address = server.accept()
        print(f"Connected with {address}")

        client.send("NICK".encode())
        nickname = client.recv(1024).decode()
        nicknames.append(nickname)
        clients.append(client)

        # Send last 20 messages from chat history
        try:
            with open("chat_history.txt", "r") as f:
                history = f.readlines()[-20:]
                for line in history:
                    client.send(encrypt(line.strip()).encode())
        except FileNotFoundError:
            pass

        broadcast(f"{nickname} joined the chat!")
        send_online_users()
        client.send("Connected to server!".encode())

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()

receive()