import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

HOST = "127.0.0.1"
PORT = 5000

def receive():
    while True:
        try:
            data, address = client.recvfrom(1024)
            print("\nClient 1:", data.decode())
        except:
            break

thread = threading.Thread(target=receive)
thread.daemon = True
thread.start()

print("Client 2 Started")

while True:
    message = input("Client 2: ")

    if message.lower() == "exit":
        break

    client.sendto(message.encode(), (HOST, PORT))

client.close()