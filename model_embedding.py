
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    cache_folder=r"D:\alpaca-trade\models"
)
texts = [
    "Nguyễn Văn A.",
    "Nguyễn Thị B."
]

embeddings = model.encode(texts) #Xử lý cả 1 flow to đùng luôn :)

print(embeddings.shape)  # thường là (2, 384)
print(embeddings[0])     # embedding câu thứ nhất
print(model.similarity(embeddings, embeddings)) #Cosine simularity