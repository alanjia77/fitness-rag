import xml.etree.ElementTree as ET
import json
import glob
import os

STUDY_TYPE_PRIORITY = {
  "meta-analysis": 5,
  "systematic-review": 4,
  "randomized controlled trial": 3,
  "cohort": 2,
  "case-study": 1,
  "other": 1
}

def detect_study_type(abstract):
  abstract = abstract.lower()
  if "meta-analysis" in abstract or "meta analysis" in abstract:
    return "meta-analysis"
  elif "systematic review" in abstract:
    return "systematic-review"
  elif "randomized controlled trial" in abstract or "randomised controlled trial" in abstract or "rct" in abstract:
    return "randomized controlled trial"
  elif "cohort" in abstract or "prospective" in abstract or "retrospective" in abstract:
    return "cohort"
  elif "case study" in abstract or "case report" in abstract:
    return "case-study"
  else:
    return "other"

def detect_sample_size(abstract):
  import re
  patterns = [r'n\s*=\s*(\d+)', r'(\d+)\s*participants', r'(\d+)\s*subjects']
  for pattern in patterns:
    match = re.search(pattern, abstract.lower())
    if match:
      return int(match.group(1))
  return None

def detect_industry_funding(abstract):
  keywords = ["funded by", "supported by", "grant from",
              "sponsored by", "received funding", "financial support"]
  return any(kw in abstract.lower() for kw in keywords)

def parse_file(path):
  papers = []

  try:
    tree = ET.parse(path)
    root = tree.getroot()
  except ET.ParseError:
    return papers

  for article in root.findall(".//PubmedArticle"):
    try:
      pmid = article.find(".//PMID").text
      title = article.findtext(".//ArticleTitle", "").strip()

      # handle structured abstracts
      abstract_parts = article.findall(".//AbstractText")
      abstract = " ".join([
        f"{p.get('Label', '')}: {p.text or ''}" 
        if p.get('Label') else (p.text or "") 
        for p in abstract_parts
      ]).strip()

      if not title or not abstract or len(abstract) < 100:
        continue

      # authors
      authors = []
      for author in article.findall(".//Author"):
        last_name = author.findtext("LastName", "")
        first_name = author.findtext("ForeName", "")
        if last_name:
          authors.append(f"{last_name} {first_name}".strip())
      
      journal = article.findtext(".//Journal/Title", "").strip()
      year = article.findtext(".//PubDate/Year", "").strip()

      papers.append({
        "pmid": pmid,
        "title": title,
        "abstract": abstract,
        "authors": authors,
        "journal": journal,
        "year": year or "unknown",
        "study_type": detect_study_type(abstract),
        "industry_funded": detect_industry_funding(f"{title} {abstract}"),
        "sample_size": detect_sample_size(abstract),
        "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
      })
    except Exception as e:
      print(f"Error parsing article in {path}: {e}")
    
  return papers

def run():
    os.makedirs("data/processed", exist_ok=True)
    all_papers = []

    for path in glob.glob("data/xml/*.xml"):
        papers = parse_file(path)
        all_papers.extend(papers)
        print(f"Parsed {path} → {len(papers)} papers")

    # deduplicate
    seen, unique = set(), []
    for p in all_papers:
        if p["pmid"] not in seen:
            seen.add(p["pmid"])
            unique.append(p)

    # audit
    from collections import Counter
    types = Counter(p["study_type"] for p in unique)
    print(f"\n✅ Total unique papers: {len(unique)}")
    print("Study types:")
    for t, n in types.most_common():
        print(f"  {t}: {n}")

    with open("data/processed/papers.json", "w") as f:
        json.dump(unique, f, indent=2)
    print("\nSaved to data/processed/papers.json")

if __name__ == "__main__":
    run()