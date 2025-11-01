# client.py
import socket
import threading

host = '10.196.224.43'  
port = 12345             

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((host, port))
print("Connected to the server.")

def receive_messages():
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            print(message)
        except:
            print("Connection closed.")
            break
threading.Thread(target=receive_messages, daemon=True).start()

try:
    while True:
        message = input("You: ")
        client_socket.sendall(message.encode('utf-8'))
except KeyboardInterrupt:
    print("Disconnecting...")
client_socket.close()
