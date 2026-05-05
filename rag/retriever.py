import chromadb

client = chromadb.PersistentClient(path="data/chromadb")
collection = client.get_collection("body_composition")

STUDY_TYPE_PRIORITY = {
  "meta-analysis": 5,
  "systematic-review": 4,
  "randomized controlled trial": 3,
  "cohort": 2,
  "case-study": 1,
  "other": 1
}

def retrieve(query, top_k=8):
  results = collection.query(
    query_texts=[query],
    n_results=top_k
  )
  
  papers = []

  for i in range(len(results['ids'][0])):
    meta = results['metadatas'][0][i]
    papers.append({
      "text": results['documents'][0][i],
      "title": meta['title'],
      "authors": meta['authors'],
      "journal": meta['journal'],
      "year": meta['year'],
      "study_type": meta['study_type'],
      "industry_funded": meta['industry_funded'],
      "sample_size": meta['sample_size'],
      "url": meta['url'],
      "evidence_score": STUDY_TYPE_PRIORITY.get(meta['study_type'], 1)
    })

  papers.sort(key=lambda x: x['evidence_score'], reverse=True)
  return papers

