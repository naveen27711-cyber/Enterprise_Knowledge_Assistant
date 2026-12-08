
# pdf documentation
from langchain_community.document_loaders import PyMuPDFLoader  #Loads PDF to text into LangChain.

loader = PyMuPDFLoader("pdfs/python_beginner_tutorial.pdf")
docs = loader.load()

# text splittter  or chunking 
from langchain_text_splitters import RecursiveCharacterTextSplitter  # Splits long text into smaller chunks.

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_documents(docs)

# Taking api key from .env file 
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# google embeddings .. 
from google import genai

client = genai.Client(api_key=api_key)

texts = [chunk.page_content for chunk in chunks]

response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=texts
)

embeddings = [item.values for item in response.embeddings]


# connecting  postgreSQL to python 

import psycopg # Psycopg is a Python library that lets Python communicate with PostgreSQL.

conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="ai_interview_coach",
    user="postgres",
    password=os.getenv("SQL_PASSWORD")
)

from pgvector.psycopg import register_vector  # Tells Postgres to handle vector data.

register_vector(conn) # This enables vector support for that database connection.
with conn.cursor() as cur:
    for i in range(len(chunks)):
        cur.execute(
            """
            INSERT INTO pdf_chunks (chunk_text, embedding, page_number)
            VALUES (%s, %s, %s)
            ON CONFLICT (chunk_text) DO NOTHING
            """,
            (
                chunks[i].page_content,
                embeddings[i],
                chunks[i].metadata["page"] + 1
            )
        )

conn.commit()
#print(chunks[0].metadata)
conn.close()