from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# ==============================
# STEP 1: Load the PDF
# ==============================

loader = PyMuPDFLoader("data/leave_policy.pdf")
documents = loader.load()

# ==============================
# STEP 2: Create the Text Splitter
# ==============================

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=350,
    chunk_overlap=70
)

# ==============================
# STEP 3: Split Documents into Chunks
# ==============================

chunks = text_splitter.split_documents(documents)

# ==============================
# STEP 4: Display Summary
# ==============================

print("=" * 60)
print(f"Original Documents : {len(documents)}")
print(f"Total Chunks       : {len(chunks)}")
print("=" * 60)

# ==============================
# STEP 5: Display First Chunk
# ==============================

print("\nFirst Chunk")
print("=" * 60)
print(chunks[0].page_content)

print("\nMetadata")
print("=" * 60)
print(chunks[0].metadata)

# ==============================
# STEP 6: Display Second Chunk
# ==============================

print("\nSecond Chunk")
print("=" * 60)
print(chunks[1].page_content)

print("\nMetadata")
print("=" * 60)
print(chunks[1].metadata)