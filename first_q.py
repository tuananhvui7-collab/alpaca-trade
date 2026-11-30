# Vecto embedding là gì
import numpy as np
import math
# import tiktoken

# enc = tiktoken.get_encoding("cl100k_base")
# def tokenizer(text):
#     return enc.encode(text)

# def decode(ids):
#     return enc.decode(ids)


def cosine_simularity(vecto_a, vecto_b):
    vecto_dot = np.dot(vecto_a, vecto_b)
    length_a = math.sqrt(sum(vecto_a[i]**2 for i in range(len(vecto_a))))
    length_b = math.sqrt(sum(vecto_b[i]**2 for i in range(len(vecto_b))))
    if length_a == 0 or length_b == 0:
        raise ValueError("Cosine similarity không xác định với vector 0")

    return vecto_dot / (length_a * length_b)

#TRA AI
for i in range(100000):
    print(f"Lần thứ {i}")
    rng = np.random.default_rng()
    ids1 = rng.uniform(-1,1, size = 10)
    ids2 = rng.uniform(-1,1,size = 10)
    output = cosine_simularity(ids1,ids2)
    print(output)
# text1  = "Nguyễn Văn A"
# text2 = "Nguyễn Thị B"


# vecto1 = tokenizer(text1)
# print(vecto1)
# print(decode(vecto1))
# vecto2 = tokenizer(text2)
# print(vecto2)
# print(decode(vecto2))
# print(cosine_simularity(vecto1, vecto2))
# # VÍ DỤ NGUYỄN VĂN A, VECTO 10 CHIỀU
# nguyen_van_a = np.array([1,2,13,123,454,1233123])

# nguyen_thi_b = np.array([2,3,411,416,775,9])

# print(np.dot(nguyen_van_a,nguyen_thi_b))

# print(math.sqrt(1**2 + 2**2))
# print(math.sqrt(2**2 + 3**2))
# print(sum(i**2 for i in range(len(nguyen_van_a))))

# for i in range(len(nguyen_van_a)): 
#     print(i)
# print(nguyen_thi_b)
# print(nguyen_van_a)

# #calculate Array

# print(nguyen_thi_b - nguyen_van_a)
# print(nguyen_thi_b * nguyen_van_a)

# print(np.dot(nguyen_van_a, nguyen_thi_b))

# print(nguyen_van_a.ndim)

# TOKENIZER (WORD) -> VECTOR EMBEDDING N DIM -> COSINE SIMULARITY
# def cosine_simularity(vecto_a, vecto_b):
#     vecto_dot = np.dot(vecto_a, vecto_b)
#     length_a = math.sqrt(sum(vecto_a[i]**2 for i in range(len(vecto_a))))
#     length_b = math.sqrt(sum(vecto_b[i]**2 for i in range(len(vecto_b))))
#     return vecto_dot / (length_a * length_b)


# print(cosine_simularity(nguyen_van_a,nguyen_thi_b))




# print(ids)          # các token ID
# print(len(ids))     # số token
# print(enc.decode(ids))  # đổi lại thành văn bản

#GIẢM CHIỀU •• Thể hiện trên không gian 2 chiều, 3 chiều bằng giải thuật PCA hoặc t-SNE