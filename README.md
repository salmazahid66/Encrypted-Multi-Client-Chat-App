# 🔐 Encrypted Multi-Client Chat Application

A secure multi-client chat application built with Python sockets, AES encryption, private messaging, and chat history support.

## 📌 Features

- 🔒 AES encryption for secure communication
- 👥 Supports multiple clients simultaneously
- 💬 Real-time messaging
- 📩 Private messaging using `@username`
- 🟢 Display online users with `/users`
- 📝 Chat history stored in `chat_history.txt`
- 📂 New users receive recent chat history upon joining
- ⚡ Multi-threaded server for handling multiple connections

---

## 🛠️ Technologies Used

- Python 3
- Socket Programming
- Threading
- PyCryptodome (AES)
- Base64 Encoding

---

## 📁 Project Structure

```
Encrypted-Multi-Client-Chat-App/
│── server.py
│── client.py
│── chat_history.txt
└── README.md
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/salmazahid66/Encrypted-Multi-Client-Chat-App.git
```

Navigate to the project folder:

```bash
cd Encrypted-Multi-Client-Chat-App
```

Install the required package:

```bash
pip install pycryptodome
```

---

## ▶️ Running the Application

### Start the Server

```bash
python server.py
```

### Start the Client

Open a new terminal and run:

```bash
python client.py
```

To connect multiple users, open additional terminals and run the client again.

---

## 💬 Available Commands

| Command | Description |
|---------|-------------|
| `/users` | View all online users |
| `@username message` | Send a private message |
| `message` | Send a message to everyone |

---

## 📷 Example

```
Choose your nickname: Salma

Hello everyone!

@Ali Hi Ali!
```

---

## 📖 How It Works

1. The server starts and listens for incoming client connections.
2. Clients connect using a unique nickname.
3. Messages are encrypted using AES before transmission.
4. The server decrypts received messages and broadcasts them to connected clients.
5. Private messages can be sent using the `@username` format.
6. Chat history is saved and shared with newly connected users.

---

## 🔮 Future Improvements

- GUI using Tkinter or PyQt
- AES-CBC/AES-GCM encryption
- User authentication
- File sharing
- Emoji support
- Group chats

---

## 👩‍💻 Author

**Salma Zahid**

---

## 📄 License

This project is developed for educational and learning purposes.
