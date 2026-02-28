import socket

PORT = 5051
SERVER = socket.gethostbyname(socket.gethostname())

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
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


def start():
    print(f"UDP Server started on {SERVER}:{PORT}")

    while True:
        try:
            msg_len_data, client_addr = server.recvfrom(64)
            msg_len_data = msg_len_data.decode('utf-8').strip()

            if not msg_len_data:
                continue

            msg_len = int(msg_len_data)

            message, client_addr = server.recvfrom(msg_len)
            message = message.decode('utf-8')

            print(f"Received from {client_addr}: {message}")

            if message == "dis":
                print(f"Client {client_addr} requested disconnect")
                continue

            response = process_message(message)
            print(f"Sending to {client_addr}: {response}")

            response_encoded = response.encode('utf-8')

            resp_len = str(len(response_encoded)).encode('utf-8')
            resp_len += b' ' * (64 - len(resp_len))

            server.sendto(resp_len, client_addr)
            server.sendto(response_encoded, client_addr)

        except Exception as e:
            print(f"Error: {e}")



print("Starting UDP server...")
start()