from sentence_transformers import SentenceTransformer


import json
from sentence_transformers import SentenceTransformer
from knowledge_brain.config import article_dir

# Load the pre-trained model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Locate chunks.json
chunks_file = article_dir.parent / "chunks.json"

# Read chunks
with open(chunks_file, "r", encoding="utf-8") as file:
    chunks = json.load(file)

all_embeddings = []

# Generate embeddings for every chunk
for chunk in chunks:
    text = chunk["text"]

    vector = model.encode(text)

    all_embeddings.append({
        "article_name": chunk["article_name"],
        "chunk_id": chunk["chunk_id"],
        "text": text,
        "embedding": vector.tolist()
    })

# Save embeddings
output_file = article_dir.parent / "embeddings.json"

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(all_embeddings, file, indent=4)

print("Total embeddings generated:", len(all_embeddings))
print("Dimensions:", len(all_embeddings[0]["embedding"]))
print("Saved at:", output_file)
