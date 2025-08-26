import socket
import threading

clients = []

def handle_client(client_socket, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    while True:
        try:
            msg = client_socket.recv(1024).decode("utf-8")
            if not msg:
                break
            print(msg)
            broadcast(f"{addr}: {msg}", client_socket)
        except:
            break
    print(f"[DISCONNECTED] {addr}")
    clients.remove(client_socket)
    client_socket.close()

def broadcast(message, sender_socket=None):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode("utf-8"))
            except:
                clients.remove(client)

def server_send():
    while True:
        msg = input("SERVER: ")
        broadcast(f"SERVER: {msg}")

def start_server(host="127.0.0.1", port=5555):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen()
    print(f"[LISTENING] Server started on {host}:{port}")

    # Start server input thread
    threading.Thread(target=server_send, daemon=True).start()
    # daemon means jab tarminal bandh hoga to automatically thread bhi bandh ho jayega
    while True:
        client_socket, addr = server.accept()
        clients.append(client_socket)
        thread = threading.Thread(target=handle_client, args=(client_socket, addr))
        thread.start()

if __name__ == "__main__":
    start_server()
