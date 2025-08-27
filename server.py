from kyber_py.kyber import Kyber512
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os
import socket

# next create a socket object 
s = socket.socket()         
print ("Socket successfully created")

# reserve a port on your computer in our 
# case it is 12345 but it can be anything 
port = 12345                

# Next bind to the port 
s.bind(('', port))         
print ("socket binded to %s" %(port)) 

# put the socket into listening mode 
s.listen(5)     
print ("socket is listening")            

# a forever loop until we interrupt it or 

# ciphertext (ct) will be recieved from client 
ct = None
pass_client = None
pass_server = 'pass'
while True: 
# Establish connection with client. 
    c, addr = s.accept()     
    print ('Got connection from', addr )

    # send a thank you message to the client. encoding to send byte type. 
    # c.send('Thank you for connecting'.encode()) 
    
    # Generate a Kyber keypair
    pk, sk = Kyber512.keygen()
    # send public key
    c.send(pk) 
    
    # key, c = Kyber512.encaps(pk)
    # _key = Kyber512.decaps(sk, c)
    while ct == None:
        print('recieve ')
        ct = c.recv(1024)
    # Close the connection with the client 
    
    
    c.close()

    # Breaking once connection closed
    break