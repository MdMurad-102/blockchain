import hashlib

def sha256(msg):
    return hashlib.sha256(msg.encode('utf-8')).hexdigest()
    
message_1 = "Hello Murad"

# property 1 : Determenistic

print("Same input Provide Same output :",sha256(message_1)==sha256(message_1))

