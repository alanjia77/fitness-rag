import json
import chromadb
import os

def run():
  with open("data/processed/papers.json") as f:
    papers = json.load(f)

  client = chromadb.PersistentClient(path="data/chromadb")

  try:
    client.delete_collection("body_composition")
  except:
    pass

  collection = client.create_collection(
    name ="body_composition",
    metadata={"hnsw:space": "cosine"}
  )

  batch_size = 50

  for i in range(0, len(papers), batch_size):
    batch = papers[i:i+batch_size]
    print(f"Embedding papers {i} to {i+len(batch)}...")

    collection.upsert(
      ids=[p["pmid"] for p in batch],
      documents=[f"{p['title']}\n\n{p['abstract']}" for p in batch],
      metadatas=[{
        "title": p["title"],
        "authors": ", ".join(p["authors"]),
        "journal": p["journal"],
        "year": p["year"],
        "study_type": p["study_type"],
        "industry_funded": str(p["industry_funded"]),
        "sample_size": str(p["sample_size"] or ""),
        "url": p["url"]
      } for p in batch]
    )

  print(f"\n Indexed {collection.count()} papers")


if __name__ == "__main__": run()