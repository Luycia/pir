import numpy as np

np.random.seed(1)


def bytes_to_int_matrix(array):
    max_len = max(len(a) for a in array)
    return np.array([np.frombuffer(a.ljust(max_len, b'\x00'), dtype=np.uint8) for a in array])


def int_to_bytes_matrix(array):
    return [bytes(a).rstrip(b'\x00') for a in array]

def int_to_str(array):
    return bytes(array).rstrip(b'\x00').decode()


def build_query(idx, num_queries, num_elements):
    query = np.random.choice([True, False], size=(num_queries, num_elements))

    # At least one items must be queried (meaning each row must have at least one item set to True)
    for row in query:
        if not row.any():
            # set random item to True
            row[np.random.randint(num_elements)] = True

    help_vec = np.bitwise_xor.reduce(query[:-1])
    target_vec = np.zeros(num_elements, dtype=bool)
    target_vec[idx] = True

    query[-1] = np.bitwise_xor(help_vec, target_vec)
    return query

def retrieve_items(query, database):
    return np.bitwise_xor.reduce(database * query[:, None])


VERBOSE = True
data = [b"Hello Bob!", b"Bye Alice :)", b"Hey there, it's me LittleTurtle"]
nr_queries = 5
idx = 0

database = bytes_to_int_matrix(data)
query = build_query(idx, nr_queries, len(data))

if VERBOSE:
    print(f"Database:\n{data}\n")
    print(f"Encoded database:\n{database}\n")
    print(f"Query:\n{query}\n")

responses = np.array([retrieve_items(q, database) for q in query])
result = int_to_str(np.bitwise_xor.reduce(responses))


print(f"Result for idx = {idx}: {result}")
