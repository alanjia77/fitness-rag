from sentence_transformers import CrossEncoder

model = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

def rerank(query, papers):
  pairs = [[query, p["text"]] for p in papers]

  scores = model.predict(pairs)

  for paper, score in zip(papers, scores):
    paper['relevance_score'] = float(score)

  return sorted(papers, key=lambda x: x['relevance_score'], reverse=True)
