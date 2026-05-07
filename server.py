import socket
import threading

server = socket.socket()
server.bind(("127.0.0.1", 5555))
server.listen()

clients = []
usernames = []

print("Server running...")

def broadcast(message):
    for client in clients:
        client.send(message)

def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)

            clients.remove(client)
            client.close()

            username = usernames[index]
            usernames.remove(username)

            broadcast(f"{username} left the chat!".encode())

            break

while True:
    client, address = server.accept()

    print("Connected with", str(address))

    # Receive username
    username = client.recv(1024).decode()

    usernames.append(username)
    clients.append(client)

    print("Username is", username)

    broadcast(f"{username} joined the chat!".encode())

    client.send("Connected to server!".encode())

    thread = threading.Thread(target=handle, args=(client,))
    thread.start()
