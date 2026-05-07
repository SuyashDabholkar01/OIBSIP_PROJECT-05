import socket
import threading

client = socket.socket()
client.connect(("127.0.0.1", 5555))

# Ask username
username = input("Enter your name: ")

# Send username to server
client.send(username.encode())

print("Connected to chat server!")

def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            print(message)
        except:
            print("Error!")
            client.close()
            break

def write():
    while True:
        msg = input("")
        message = f"{username}: {msg}"
        client.send(message.encode())

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()
