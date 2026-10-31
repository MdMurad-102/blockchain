import hashlib
from pstats import SortKey
import base58
import socket


HOST = '127.0.0.1'
PORT = 5000

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)

server.bind((HOST,PORT))
server.listen(1)

print("Node 2 Server Started...")
print("Waiting for Node 1...")

while True:
    conn ,addr = server.accept()
    print("Connected with node 1",addr)
    
    data = conn.recv(1024)
    address = data.decode('utf-8')
    
    print("\nReceived Bitcoin Address:")
    print(address)
    
    try:
        decode = base58.b58decode(address)
        payload = decode[:-4]
        check_sum = decode[-4:]
        cal_cm = hashlib.sha256(
            hashlib.sha256(payload).digest()
        ).digest()[:4]
        if(cal_cm==check_sum):
           print("Address is Valid")
        else:
         print("\nBitcoin Address is INVALID!")
          
    except Exception :
        print("\nAddress is Invalid")
    conn.close()

    print("\nConnection Closed.")
    