import socket
import threading

PORT = 5051
SERVER = socket.gethostbyname(socket.gethostname())
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
ADDR = (SERVER, PORT)
server.bind(ADDR)

def process_message(message):
    if len(message) < 2:  
        return message
    
    command = message[0]
    content = message[1:]
    
    if command == 'A':
        return ''.join(sorted(content, reverse=True))
    elif command == 'C':
        return ''.join(sorted(content))
    elif command == 'D':
        return content.upper()
    else:
        return message

def handleClient(conn, addr):
    print(f"New connection from {addr}")
    connected = True
    
    while connected:
        try:
            msg_len_data = conn.recv(64).decode('utf-8')
            if not msg_len_data:
                break
                
            msg_len = int(msg_len_data)
            
            message = conn.recv(msg_len).decode('utf-8')
            
            print(f"Received from {addr}: {message}")
            
            if message == "dis":
                print(f"Client {addr} requested disconnect")
                connected = False
                break
            
            response = process_message(message)
            print(f"Sending to {addr}: {response}")
            
            response_encoded = response.encode('utf-8')
            resp_len = str(len(response_encoded)).encode('utf-8')
            resp_len += b' ' * (64 - len(resp_len))
            conn.send(resp_len)
            conn.send(response_encoded)
            
        except (ConnectionError) as e:
            print(f"Error with client {addr}: {e}")
            break
    
    conn.close()
    print(f"Connection with {addr} closed")

def start():
    server.listen()
    print(f"Server started on {SERVER}:{PORT}")
    
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handleClient, args=(conn, addr))
        thread.start()
        print(f"Active connections: {threading.active_count() - 1}")

print("Starting server...")
start()