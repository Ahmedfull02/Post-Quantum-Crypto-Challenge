# Import the necessary components from the kyber-py library
from kyber_py.kyber import Kyber512
import time

# Generate public and secret ky
pk, sk = Kyber512.keygen()

# Encapsulate a shared key
key, ct = Kyber512.encaps(ek)

# Decapsulate to retrieve the shared key
retrieved_key = Kyber512.decaps(dk, ct)

# Verify that the encapsulated and decapsulated keys match
assert key == retrieved_key

print("Key encapsulation and decapsulation were successful!")