import socket

PORT = 5051
SERVER = socket.gethostbyname(socket.gethostname())
client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
ADDR = (SERVER,PORT)
client.connect(ADDR)

def send(msg):
    msg = msg.encode('utf-8')
    msg_len = len(msg)
    send_len = str(msg_len).encode('utf-8')
    send_len += b' ' * (64 - len(send_len))
    client.send(send_len)
    client.send(msg)

    if msg.decode('utf-8') == "dis":
        return None

    resp_len_data = client.recv(64).decode('utf-8').strip()
    if not resp_len_data:
        return None
    resp_len = int(resp_len_data)
    response = client.recv(resp_len).decode('utf-8')
    return response

msgs=['Ayousefnabil','Cyousefnabil','Dyousefnabil','yousefnabil']
for msg in msgs:
    response = send(msg)
    if response is None:
        print("Disconnected.")
        break
    print(f"Server response: {response}")