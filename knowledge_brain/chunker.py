from knowledge_brain.config import article_dir
import json

def chunk_text(
    text, chunk_size =500, overlap = 50
):
    chunks =[]
    start = 0
    while start < len(text):
        end = start +chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

def process_articles_text():

    article_files = list(article_dir.glob("*.txt"))

    print("Total articles found:", len(article_files))

    all_chunks = []

    for file_path in article_files:

        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        chunks = chunk_text(text)

        print("\nArticle:", file_path.name)
        print("Total chunks:", len(chunks))

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "article_name": file_path.name,
                "chunk_id": index,
                "text": chunk
            })

    
    output_file = article_dir.parent / "chunks.json" # Save all chunks into a JSON file

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(all_chunks, file, indent=4, ensure_ascii=False)

    print("\nTotal chunks created:", len(all_chunks))
    print("Chunks saved at:", output_file)

if __name__ == "__main__":
    process_articles_text()