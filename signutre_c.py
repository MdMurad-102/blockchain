import hashlib
import socket
from ecdsa import SigningKey,SECP256k1

message = b"Hello Bangladesh"
print("Message :",message.decode())
message_hash = hashlib.sha256(message).hexdigest()
print("Message hash ",message_hash)

private_key = SigningKey.generate(curve=SECP256k1)
public_key = private_key.get_verifying_key()

print("Private Key :",private_key.to_string().hex())
print("Public Key :",public_key.to_string().hex())

signature = private_key.sign(message,hashfunc=hashlib.sha256)
public_key = public_key.to_string().hex()
print("Signature ",signature.hex())

data = f"{message.decode()}|{public_key}|{signature.hex()}".encode()

client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect(('127.0.0.1',5000))
client.sendall(len(data).to_bytes(4,'big')+data)
print("Data Send")
client.close()
