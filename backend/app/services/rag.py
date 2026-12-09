
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pypdf import PdfReader

BASE_DIR = Path(__file__).resolve().parents[3]
load_dotenv(BASE_DIR / ".env")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

EMBEDDING_MODEL = "gemini-embedding-001"
GENERATION_MODEL = "gemini-3.5-flash-lite"

DATA_DIR = BASE_DIR / "backend" / "data"
STORE_FILE = DATA_DIR / "vector_store.json"


def load_store():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if STORE_FILE.exists():
        with open(STORE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return []


def save_store(records):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(STORE_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file)


def split_text(text, chunk_size=1200, overlap=200):
    text = " ".join(text.split())
    chunks = []

    start = 0
    while start < len(text):
        chunk = text[start:start + chunk_size].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def generate_embeddings(texts, task_type):
    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=texts,
        config=types.EmbedContentConfig(
            task_type=task_type,
            output_dimensionality=768
        )
    )

    return [item.values for item in response.embeddings]


def ingest_pdf(pdf_bytes, filename, product_id):
    import io

    reader = PdfReader(io.BytesIO(pdf_bytes))
    chunks = []

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""

        for chunk in split_text(page_text):
            chunks.append({
                "text": chunk,
                "source": filename,
                "page": page_number,
                "product_id": product_id
            })

    if not chunks:
        raise ValueError("No extractable text found in this PDF.")

    for start in range(0, len(chunks), 50):
        batch = chunks[start:start + 50]

        vectors = generate_embeddings(
            [item["text"] for item in batch],
            "RETRIEVAL_DOCUMENT"
        )

        if len(vectors) != len(batch):
            raise ValueError("Embedding count does not match chunk count.")

        for item, vector in zip(batch, vectors):
            item["embedding"] = vector

    records = load_store()

    # Replace an existing copy of this manual for this product.
    records = [
        item for item in records
        if not (
            item.get("source") == filename
            and item.get("product_id") == product_id
        )
    ]

    records.extend(chunks)
    save_store(records)

    return len(chunks)


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(y * y for y in b) ** 0.5

    if not norm_a or not norm_b:
        return 0

    return dot / (norm_a * norm_b)


def ask_manual(question, product_id):
    records = load_store()

    # Retrieve only chunks belonging to the selected product.
    product_records = [
        item for item in records
        if item.get("product_id") == product_id
    ]

    if not product_records:
        raise ValueError(
            "No manual is indexed for this product. Upload its PDF first."
        )

    query_vector = generate_embeddings(
        [question],
        "RETRIEVAL_QUERY"
    )[0]

    ranked = sorted(
        product_records,
        key=lambda item: cosine_similarity(
            query_vector, item["embedding"]
        ),
        reverse=True
    )

    relevant = ranked[:4]

    context = "\n\n".join(
        f"Source: {item['source']}, Page: {item['page']}\n{item['text']}"
        for item in relevant
    )

    prompt = f"""
    You are Revivo, an AI-powered product care assistant.

    Answer using the supplied product manual excerpts as your primary source.

    Rules:
    - Do not invent manufacturer instructions.
    - If the excerpts do not contain the answer, say that the retrieved
      excerpts do not provide the information.
    - Do not claim that the entire manual was checked.
    - Distinguish manual information from general safety advice.
    - Never instruct users to open electrical appliances or handle
      live electrical components.
    - Recommend a qualified technician for hazardous repairs.

    PRODUCT MANUAL EXCERPTS:
    {context}

    USER QUESTION:
    {question}
    """

    response = client.models.generate_content(
        model=GENERATION_MODEL,
        contents=prompt
    )

    return {
        "product_id": product_id,
        "answer": response.text,
        "sources": [
            {
                "filename": item["source"],
                "page": item["page"],
                "similarity": round(
                    cosine_similarity(query_vector, item["embedding"]), 4
                )
            }
            for item in relevant
        ]
    }
