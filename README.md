# AI Tech Consultant – Knowledge Brain

## 1. Project Overview

The AI Tech Consultant is designed to help a software business answer customer questions, process customer emails, and convert meeting discussions into project scopes and proposals.

The project consists of three main components:

1. Knowledge Brain
2. Inbox Agent
3. Meeting to Scope

This README documents the implementation progress of the Knowledge Brain component.

## 2. Knowledge Brain

The Knowledge Brain acts as the central knowledge source for the AI Tech Consultant.

Its purpose is to collect help articles from Brilliant Directories, process the content, generate embeddings, and retrieve relevant information to answer customer questions.

### Technology Stack

- Python
- Requests
- BeautifulSoup
- XML ElementTree
- Sentence Transformers
- JSON
- VS Code

## 3. Project Structure

```text
AI-Tech-Consultant/
│
├── knowledge_brain/
│   ├── crawler.py
│   ├── chunker.py
│   ├── config.py
│   └── embeddings.py
│
├── data/
│   ├── articles/
│   ├── chunks.json
│   └── embeddings.json  (to be generated)
│
└── README.md
```

## 4. Implementation Progress

### Step 1: Web Crawling

The first step was to collect knowledge-base articles from the Brilliant Directories Solution Center.

Source:
https://support.brilliantdirectories.com/support/sitemap.xml

Implementation:

- Used the Requests library to access the website.
- Used XML ElementTree to parse the sitemap.
- Checked website crawling permissions using robots.txt.
- Used BeautifulSoup to extract article titles and text.
- Filtered URLs to collect support solution articles.
- Saved downloaded article content as text files.

**Current progress:** Successfully downloaded five help articles.

### Step 2: Text Extraction

BeautifulSoup was used to extract text from the downloaded HTML pages.

The extracted information includes:

- Article title
- Article content

The extracted text was saved in the `data/articles/` directory.

### Step 3: Text Chunking

Large articles are divided into smaller text sections called chunks.

This makes it easier for an embedding model to process the content and for a retrieval system to find relevant information.

Implemented a `chunk_text()` function in `chunker.py`.

Current configuration:

- Chunk size: 500 characters
- Chunk overlap: 50 characters

Chunk overlap helps preserve context between consecutive chunks.

The generated chunks contain:

- Article name
- Chunk ID
- Text content

All chunks are saved in:

`data/chunks.json`

### Step 4: Embedding Model Setup

Embeddings convert text into numerical representations called vectors.

These vectors help identify semantically similar content, even when the wording of a question differs from the wording in an article.

Installed the Sentence Transformers library:

```bash
python -m pip install sentence-transformers
```

Selected the pre-trained model:

`all-MiniLM-L6-v2`

This model generates 384-dimensional embeddings.

A sample embedding was generated using:

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

text = "How to reset my password"

vector = model.encode(text)

print(vector)
print(len(vector))
```

The model handles tokenization, embedding lookup, neural network processing, and vector generation internally.

## 5. Current Implementation Status

| Component | Status |
|---|---|
| Python environment setup | Completed |
| Web crawling | Completed |
| Article extraction | Completed |
| Downloading five articles | Completed |
| Text chunking | Completed |
| Saving chunks to JSON | Completed |
| Sentence Transformers installation | Completed |
| Loading pre-trained model | Completed |
| Generating sample embedding | Completed |
| Generating embeddings for all chunks | Next step |
| Vector database integration | Pending |
| Semantic search | Pending |
| RAG implementation | Pending |
| API development | Pending |

## 6. Next Steps

The next development activities are:

1. Generate embeddings for all article chunks.
2. Save the embeddings along with their article names, chunk IDs, and original text.
3. Integrate a vector database.
4. Implement semantic search.
5. Retrieve relevant article chunks based on user questions.
6. Generate answers using an LLM.
7. Include source citations in generated answers.
8. Develop an API to make the Knowledge Brain accessible to the other project components.

## 7. Expected Outcome

The Knowledge Brain should be able to:

- Store knowledge-base articles.
- Convert article chunks into numerical vectors.
- Search for semantically relevant information.
- Retrieve relevant content for customer questions.
- Generate evidence-based answers with citations.
- Abstain or escalate when the available information does not support an answer.

**Note:** This README reflects the implementation completed so far. Features that have not yet been implemented are marked as pending rather than completed.