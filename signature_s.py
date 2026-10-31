import hashlib
import socket
from ecdsa import VerifyingKey , BadSignatureError,SECP256k1

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)

server.bind(('127.0.0.1',5000))
server.listen(1)

print("Wating for client")

conn, addr = server.accept()

print("Client connected ",addr)

size = int.from_bytes(conn.recv(4),'big')

data = b''
while len(data)<size:
     data+=conn.recv(size-len(data))

message , public_key ,signature = data.decode().split('|')

public_key = VerifyingKey.from_string(
   bytes.fromhex(public_key),
   curve=SECP256k1
)
signature = bytes.fromhex(signature)

try:
    public_key.verify(signature,message.encode(),hashfunc=hashlib.sha256)
    print("Message :",message)
    print("Signature Verifaction success")
except BadSignatureError :
       print("Verifaction Falied")
conn.close()
server.close()