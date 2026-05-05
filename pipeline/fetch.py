import requests
import os
import time
import json
from pipeline.queries import QUERIES, FETCH_LIMITS

ENTREZ_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

def search_pubmed(query, max_results):
  r = requests.get(f"{ENTREZ_BASE}/esearch.fcgi", params={
    "db": "pubmed",
    "term": query,
    "retmax": max_results,
    "retmode": "json",
    "sort": "relevance"
    })
  r.raise_for_status()
  return r.json()["esearchresult"]["idlist"]

def fetch_xml(ids):
  r = requests.get(f"{ENTREZ_BASE}/efetch.fcgi", params={
    "db": "pubmed",
    "id": ",".join(ids),
    "retmode": "xml"
    })
  r.raise_for_status()
  return r.text


def run():
  os.makedirs("data/xml", exist_ok=True)
  all_ids = {}

  for name, query in QUERIES.items():
    limit = FETCH_LIMITS[name]
    print(f"Fetching articles for {name} (limit: {limit})")
    ids = search_pubmed(query, limit)
    print(f"Found {len(ids)} articles for {name}")
    for id in ids:
      all_ids[id] = name
    time.sleep(1)

    print(f"\nTotal unique articles found: {len(all_ids)}")

    # save the ids to a file for reference
    with open("data/article_ids.json", "w") as f:
      json.dump(all_ids, f, indent=2)
    
  # fetch the XML for all unique IDs
  all_ids_list = list(all_ids.keys())
  for i in range(0, len(all_ids_list), 100):
    batch_ids = all_ids_list[i:i+100]
    print(f"Fetching XML for articles {i} to {i+len(batch_ids)}")
    xml = fetch_xml(batch_ids)
    with open(f"data/xml/articles_{i}_{i+len(batch_ids)}.xml", "w") as f:
      f.write(xml)
    time.sleep(1)

    print(f"Finished fetching XML for articles {i} to {i+len(batch_ids)}\n")

if __name__ == "__main__":  run()