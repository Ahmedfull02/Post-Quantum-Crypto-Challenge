from kyber_py.kyber import Kyber512
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import socket
from time import sleep

# Create a socket object
s = socket.socket()
print("Socket successfully created")

# Reserve a port 
port = 12345

# Bind to the port
s.bind(('', port))
print("Socket binded to %s" % (port))

# Put the socket into listening mode
s.listen(5)
print("Socket is listening")

# Password reserved in server
pass_server = b'pass'

while True:
    # Establish connection with client
    c, addr = s.accept()
    print('Got connection from', addr)

    # Generate a Kyber keypair
    print("Generating a Kyber keypair...")
    pk, sk = Kyber512.keygen()

    # Send public key
    c.send(pk)
    print("Public key sent!")

    # Receive ciphertext from client
    ct = c.recv(1024)
    if ct:
        print("Ciphertext received successfully!")

    # Generate key from ciphertext
    kc = Kyber512.decaps(sk, ct)
    print("Key generated.")

    # Check if the password is correct
    response = b'False'
    while response == b'False':       
        # Receive nonce and encrypted password
        nonce = c.recv(12)
        if nonce != None : print("Nonce is recieved")
        sleep(3)
        ctc = c.recv(1024)
        if ctc != None : print("ctc is recieved")

        # Decrypt the password
        aesgcm = AESGCM(kc)
        try:
            decrypted_password = aesgcm.decrypt(nonce, ctc, None)
            print("Decrypted Password:", decrypted_password.decode())
            if decrypted_password != pass_server:
                print("This password is not correct")
                c.send(response)
            else:
                print("Correct password")
                response = b'True'
                c.sendall(response)
        except Exception as e:
            print("Decryption failed:", e)
            c.send(response)

    c.close()
    break  


