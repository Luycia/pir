import numpy as np
from phe import paillier

database = [[1, 0, 1], [1, 1, 0], [0, 1, 0]]
query = [1, 0, 0]

public_key, private_key = paillier.generate_paillier_keypair()
query_enc = np.array([public_key.encrypt(q) for q in query])

response = query_enc @ database
result = [private_key.decrypt(r) for r in response]
print(result)