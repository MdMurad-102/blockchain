
import click
import hashlib
import base58
import socket
from ecdsa import SigningKey,SECP256k1

private_key = SigningKey.generate(curve=SECP256k1)
publice_key = private_key.get_verifying_key()

private_key = private_key.to_string()
publice_key = publice_key.to_string()

print("Private Key :",private_key.hex())
print("Publice Key :",publice_key.hex())


sha = hashlib.sha256(publice_key).digest()
print("Sha 1 ",sha)

ripemd = hashlib.new("ripemd160",sha).digest()
print("Ripemd ",ripemd.hex())

prefix = b'\x00'

payload = prefix+ripemd 

print("Full Payload ",payload)

check_sum = hashlib.sha256(
    hashlib.sha256(payload).digest()
).digest()[:4]

print("Check sum :",check_sum.hex())

f_payload = payload+check_sum 

address = base58.b58encode(f_payload).decode()
print("Final address is ",address)


HOST = '127.0.0.1'
PORT = 5000
client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

print("Connecting to node 2___")
client.connect((HOST,PORT))
print("Connected Successfully")
address+='a'
client.sendall(address.encode('utf-8'))
print("Bitcoind Address send successfully")
client.close()
print("node Closed")
