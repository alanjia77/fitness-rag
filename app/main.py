import streamlit as st
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.generator import answer

st.set_page_config(page_title="Research-Based Nutrition & Fitness Assistant", page_icon="🍎")
st.title("🍎 Research-Based Nutrition & Fitness Assistant")
st.caption("Answers grounded in PubMed research")

EXAMPLES = [
    "How much protein do I need to build muscle?",
    "Does creatine help with body composition?",
    "Is intermittent fasting effective for fat loss?",
    "How does sleep affect muscle growth?",
    "What's the optimal rep range for hypertrophy?",
    "Are there any supplements that can help with weight loss?",
    "How does alcohol consumption affect fitness progress?",
]

st.markdown("**Try asking:**")
cols = st.columns(len(EXAMPLES))
for i, example in enumerate(EXAMPLES):
    if cols[i].button(example, key=f"ex_{i}", use_container_width=True):
        st.session_state.question = example
  
question = st.text_input(
  "Ask a nutrition or fitness question:", 
  value = st.session_state.get("question", ""),
  placeholder="e.g. 'How much protein do I need to build muscle?'",
)

if question:
  with st.spinner("Finding relevant research and generating answer..."):
    result = answer(question)

  st.markdown("### Answer:")
  st.write(result["answer"])

  st.markdown("### Sources:")
  for i, paper in enumerate(result["sources"]):
    badge = {
      "meta-analysis": "🔬 Meta-analysis",
      "systematic-review": "📚 Systematic Review",
      "randomized controlled trial": "🎲 RCT",
      "cohort": "👥 Cohort Study",
    }.get(paper["study_type"], "📄 Other")

    with st.expander(f"[{i+1}] {paper['title']} ({paper['year']})"):
      st.markdown(f"**Evidence level:** {badge}")
      if paper["industry_funded"] == "True":
        st.warning("⚠️ Potential industry funding detected")
      st.markdown(f"**Journal:** {paper['journal']}")
      st.markdown(f"**Sample size:** {paper['sample_size']}")
      st.markdown(f"[Read on PubMed]({paper['url']})")