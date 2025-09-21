import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import re
from pathlib import Path
import numpy as np

# --- Load cleaned text ---
clean_txt_path = Path("KanMenTer_clean.txt")
text = clean_txt_path.read_text(encoding="utf-8")

# --- Split into sentences ---
sentences = re.split(r"[.!?]+", text)
sentences = [s.strip() for s in sentences if s.strip()]

# --- Split into words (Kazakh letters only) ---
words = re.findall(r"[А-Яа-яӘәІіҢңҒғҮүҰұҚқӨөҺһ\-]+", text)

# --- Metrics ---
total_words = len(words)
total_sentences = len(sentences)
unique_words = len(set(words))
avg_sentence_length = total_words / total_sentences if total_sentences > 0 else 0

# --- Word frequencies ---
word_counts = Counter([w.lower() for w in words])
top20 = word_counts.most_common(20)
df_top20 = pd.DataFrame(top20, columns=["Word", "Frequency"])

# --- Word lengths ---
word_lengths_list = [len(w) for w in words]
length_counts = Counter(word_lengths_list)
df_lengths = pd.DataFrame(length_counts.items(), columns=["Length", "Count"]).sort_values("Length")

# --- Letter frequencies ---
letters = re.findall(r"[А-Яа-яӘәІіҢңҒғҮүҰұҚқӨөҺһ]", text)
letter_counts = Counter([l.lower() for l in letters])
df_letters = pd.DataFrame(letter_counts.items(), columns=["Letter", "Count"]).sort_values("Letter")

# --- Streamlit UI ---
st.set_page_config(page_title="Kazakh Literature Analysis", layout="wide")
st.title("📚 Kazakh Literature Analysis")
st.subheader("Қан мен тер – Әбді-Жәмил Нұрпейісов")

# Tabs
tab1, tab2, tab3, tab5 = st.tabs([
    "📖 Overview", 
    "🔝 Top Words", 
    "📊 Bubble Chart", 
    "📈 Other Stats"
])

# --- Tab 1: Overview ---
with tab1:
    st.markdown("### Book Statistics")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total words", f"{total_words:,}")
    col2.metric("Total sentences", f"{total_sentences:,}")
    col3.metric("Unique words", f"{unique_words:,}")
    col4.metric("Avg sentence length", f"{round(avg_sentence_length, 2)} words")

# --- Tab 2: Top Words ---
with tab2:
    st.markdown("### Top-20 Most Frequent Words")
    st.dataframe(df_top20)

# --- Tab 3: Bubble Chart ---
with tab3:
    st.markdown("### Top-20 Word Frequency Bubble Chart")
    fig, ax = plt.subplots(figsize=(14,7))
    sizes = [freq*20 for freq in df_top20["Frequency"]]
    scatter = ax.scatter(df_top20["Word"], df_top20["Frequency"], s=sizes, c=df_top20["Frequency"], cmap="plasma", alpha=0.7)
    ax.set_ylabel("Frequency")
    ax.set_title("Bubble Chart of Top-20 Words", fontsize=16, weight="bold")
    plt.xticks(rotation=45)
    plt.colorbar(scatter, ax=ax, label="Frequency")
    st.pyplot(fig)

# --- Tab 5: Other Stats ---
with tab5:
    st.markdown("### Word Length Distribution")
    fig, ax = plt.subplots(figsize=(14,7))
    bars = ax.bar(df_lengths["Length"], df_lengths["Count"], color=plt.cm.viridis(df_lengths["Count"]/df_lengths["Count"].max()))
    ax.set_xlabel("Word Length")
    ax.set_ylabel("Number of Words")
    ax.set_title("Distribution of Word Lengths", fontsize=16, weight="bold")
    st.pyplot(fig)
    
    st.markdown("### Letter Frequency Heatmap")
    fig, ax = plt.subplots(figsize=(14,7))
    ax.bar(df_letters["Letter"], df_letters["Count"], color=plt.cm.magma(df_letters["Count"]/df_letters["Count"].max()))
    ax.set_xlabel("Letter")
    ax.set_ylabel("Frequency")
    ax.set_title("Letter Frequency in the Book", fontsize=16, weight="bold")
    st.pyplot(fig)
