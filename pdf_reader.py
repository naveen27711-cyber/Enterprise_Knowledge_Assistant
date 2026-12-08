
# Load environment variables
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Gemini embedding client
from google import genai

client = genai.Client(api_key=api_key)

# User question
question = " write the list example  ?"

# Convert question into embedding
response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=question
)

query_embedding = response.embeddings[0].values

# PostgreSQL connection
import psycopg
from pgvector import Vector
from pgvector.psycopg import register_vector

conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="ai_interview_coach",
    user="postgres",
    password=os.getenv("SQL_PASSWORD")
)

register_vector(conn)

query_embedding = Vector(query_embedding)

# Vector search
with conn.cursor() as cur:
    cur.execute(
        """
        SELECT id, chunk_text,
               embedding <=> %s AS distance
        FROM pdf_chunks
        WHERE embedding <=> %s < 0.50
        ORDER BY distance
        LIMIT 1;
        """,
        (query_embedding, query_embedding)
    )

    results = cur.fetchall()

conn.close()

if results:
    row_id, chunk_text, distance = results[0]

    context = chunk_text

    prompt = f"""
    Answer the question clearly and naturally using only the context.
    Use a maximum of 2-3 sentences. Avoid unnecessary explanations.

    Context:
    {context}

    Question:
    {question}

    If the answer is not in the context, say:
    "I don't know."
    """

    # Generate answer using Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    print("AI Answer:")
    print(response.text)

else:
    print("No relevant information found in the PDF.")