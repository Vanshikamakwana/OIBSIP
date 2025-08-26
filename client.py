import socket
import threading

def receive_messages(client_socket):
    while True:
        try:
            msg = client_socket.recv(1024).decode("utf-8")
            if msg:
                print(msg)
        except:
            print("Disconnected from server.")
            break

def start_client(host="127.0.0.1", port=5555):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # AF = Address Family
    # INET = Internet (IPv4)
    # socket.SOCK_STREAM la  matlab Ye specify karta hai ki hum stream socket chahte hain. Stream socket ka matlab → TCP protocol use hoga.
    client_socket.connect((host, port))
    
    # Thread to keep receiving messages
    threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()
    
    print("Connected to chat! Type your message and press Enter. Type 'quit' to exit.")
    while True:
        msg = input(" ")
        if msg.lower() == "quit":
            client_socket.close()
            break
        
        client_socket.send(msg.encode("utf-8"))

if __name__ == "__main__":
    start_client()
