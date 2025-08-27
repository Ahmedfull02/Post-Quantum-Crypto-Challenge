from kyber_py.kyber import Kyber512
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os
import socket
from time import sleep

# Create a socket object
s = socket.socket()
response = None
# Define the port 
port = 12345

# Connect to the server
s.connect(('127.0.0.1', port))

# Receive public key from server
print("Receiving public key...")
sleep(1)
pk = s.recv(1024)
print('Public key received successfully')

# Create a ciphertext and a shared secret using server's public key
key_client, ct = Kyber512.encaps(pk)
print("Sending Ciphertext")
sleep(1)
s.sendall(ct)
print('Ciphertext sent successfully')

# Recieve the response of connection 
response = b'False'

while response == b'False':
    # Input and encrypt password
    pass_client = input("Enter your password: ").encode()

    aesgcm = AESGCM(key_client)
    nonce = os.urandom(12)
    ctc = aesgcm.encrypt(nonce, pass_client, None)

    # Send the nonce and encrypted password to the server
    s.sendall(nonce)
    print("Nonce sent.")
    s.sendall(ctc)
    print("Encrypted password sent.")
    
    print("Waiting for response...")
    response = s.recv(1024)  # Receive the response as bytes
    if response == b'False':
        print("Password incorrect, retry.")
    else:
        print("Password is correct.")
# Close the connection
s.close()