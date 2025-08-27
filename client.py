from kyber_py.kyber import Kyber512
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os, sys
import socket

import socket             

# Create a socket object 
s = socket.socket()         

# Define the port on which you want to connect 
port = 12345                

# connect to the server on local computer 
s.connect(('127.0.0.1', port)) 

# receive data from the server and decoding to get the string.
print("Recieved message :")
pk = s.recv(1024)
print('Pair key is collected succesfully')

# Now creating a ciphertext (ct) and a shared secret (ss) using server pk
key, ct = Kyber512.encaps(pk)

s.send(ct)
print('ciphertext sended succesfully')

# close the connection 
s.close()     