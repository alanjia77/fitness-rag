import anthropic
import os
from dotenv import load_dotenv
from rag.retriever import retrieve
from rag.reranker import rerank

load_dotenv()
client = anthropic.Client(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """ You are an evidence-based nutrition and fitness assistant. 
Answer questions using only the provided research abstracts. 
Always:
- Cite specific studies using [1], [2], etc.
- Mention study type (meta-analysis, RCT, etc.)
- Note sample sizes when relevant
- Flag if evidence is weak, mixed or conflicting
- Be honest about limitations and uncertainties in the evidence
Never make claims not supported by the provided studies."""

def answer(question):
  papers = retrieve(question)

  papers = rerank(question, papers)

  if not papers:
    return "Sorry, I couldn't find any relevant studies to answer your question."

  context_parts = []
  for i, paper in enumerate(papers):
    funding_flag = " ⚠️ Industry funded" if paper["industry_funded"] else ""
    context_parts.append(
      f"[{i+1}] {paper['title']} ({paper['year']}){funding_flag}\n"
      f"Type: {paper['study_type']} | "
      f"Sample size: {paper['sample_size']} | "
      f"Journal: {paper['journal']}\n"
      f"{paper['text'][:800]}"
    )

  context = "\n\n---\n\n".join(context_parts)

  response = client.messages.create(
      model="claude-sonnet-4-20250514",
      max_tokens=1000,
      system=SYSTEM_PROMPT,
      messages=[{
          "role": "user",
          "content": f"Research context:\n\n{context}\n\nQuestion: {question}"
      }]
  )

  return {
    "answer": response.content[0].text,
    "sources": papers
  }