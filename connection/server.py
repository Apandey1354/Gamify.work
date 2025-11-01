# server.py
import socket
import threading

host = '0.0.0.0'  # Accepts connections from any IP on the network
port = 12345      # Port number to listen on

# Create and bind the server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((host, port))
server_socket.listen(5)
print(f"Server is listening on port {port}...")

clients = []

def handle_client(client_socket, client_address):
    print(f"Client connected from {client_address}")

    while True:
        try:
            # Receive message from the client
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            print(f"Received from {client_address}: {message}")

            # Broadcast the message to all other clients
            for client in clients:
                if client != client_socket:
                    client.sendall(f"From {client_address}: {message}".encode('utf-8'))
        except:
            break

    # Remove the client and close the connection
    print(f"Client {client_address} disconnected.")
    clients.remove(client_socket)
    client_socket.close()

while True:
    client_socket, client_address = server_socket.accept()
    clients.append(client_socket)
    threading.Thread(target=handle_client, args=(client_socket, client_address)).start()
