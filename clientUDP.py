import socket

PORT = 5051
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


def send(msg):
    msg_encoded = msg.encode('utf-8')
    msg_len = len(msg_encoded)

    send_len = str(msg_len).encode('utf-8')
    send_len += b' ' * (64 - len(send_len))

    client.sendto(send_len, ADDR)
    client.sendto(msg_encoded, ADDR)

    if msg == "dis":
        return None

    resp_len_data, _ = client.recvfrom(64)
    resp_len = int(resp_len_data.decode('utf-8').strip())

    response_data, _ = client.recvfrom(resp_len)
    response = response_data.decode('utf-8')

    return response


msgs=['Ayousefnabil','Cyousefnabil','Dyousefnabil','yousefnabil']
for msg in msgs:
    response = send(msg)
    if response is None:
        print("Disconnected.")
        break
    print(f"Server response: {response}")

client.close()