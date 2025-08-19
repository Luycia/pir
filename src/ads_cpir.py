import json

import numpy as np
from phe import paillier


class PIRPallier:
    def __init__(self, dataset: np.ndarray):
        if len(dataset.shape) != 2:
            raise ValueError("Matrix has to be 2-dimensional")
        if dataset.shape[0] != dataset.shape[1]:
            raise ValueError("Matrix has to be symmetrical")
        
        self.dataset = dataset
        self.columns = dataset.shape[0]
        self.public_key, self.private_key = paillier.generate_paillier_keypair()

    def get_query(self, i: int) -> list[paillier.EncryptedNumber]:
        c = i % self.columns
        query = self.columns * [0]
        query[c] = 1

        return [self.public_key.encrypt(q) for q in query]

    def get_row(self, i: int, enc_responses: np.ndarray):
        r = i // self.columns
        return self.private_key.decrypt(enc_responses[r])
    
    def get(self, i: int):
        query = self.get_query(i)
        responses_enc = self.dataset @ query
        element = self.get_row(i, responses_enc)

        return element


def create_advertiser(n: int):
    advertiser = []
    for i in range(n):
        entry = {'advertiser': chr(ord('A') + i), 'payment': {'pay': i + 1}}
        advertiser.append(json.dumps(entry))

    return np.array(advertiser)

def encode_dataset(arr: np.ndarray):
    return np.array([int.from_bytes(a.encode('utf-8'), 'big') for a in arr])


advertiser = create_advertiser(9)
advertiser_encoded = encode_dataset(advertiser).reshape(int(np.sqrt(len(advertiser))), -1)
pir = PIRPallier(advertiser_encoded)


i = 3
print(f"Get advertiser {i}", advertiser[i])
print("Decoded", pir.get(i).to_bytes(len(advertiser[i]), 'big').decode('utf-8'))
