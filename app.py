import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Netflix Data Dashboard",
    page_icon="🎬",
    layout="wide"
)

# -----------------------------
# Title
# -----------------------------
st.title("🎬 Netflix Data Cleaning & Visualization Dashboard")

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("netflix_titles.csv")

# Original rows
original_rows = len(df)

# -----------------------------
# Data Cleaning
# -----------------------------
df.fillna("Unknown", inplace=True)
df.drop_duplicates(inplace=True)

# Cleaned rows
cleaned_rows = len(df)

# -----------------------------
# Dataset Preview
# -----------------------------
st.subheader("📋 Dataset Preview")
st.dataframe(df.head())

# -----------------------------
# Data Cleaning Summary
# -----------------------------
st.subheader("🧹 Data Cleaning Summary")

st.write(f"**Original Rows:** {original_rows}")
st.write(f"**Rows After Cleaning:** {cleaned_rows}")
st.write("✅ Missing values handled")
st.write("✅ Duplicate rows removed")

# -----------------------------
# Metrics
# -----------------------------
movies = len(df[df["type"] == "Movie"])
tvshows = len(df[df["type"] == "TV Show"])

col1, col2 = st.columns(2)

with col1:
    st.metric("🎥 Movies", movies)

with col2:
    st.metric("📺 TV Shows", tvshows)

# =====================================================
# Graph 1
# =====================================================

st.subheader("🎥 Movies vs TV Shows")

fig1, ax1 = plt.subplots(figsize=(6,4))
sns.countplot(data=df, x="type", ax=ax1)
ax1.set_xlabel("Type")
ax1.set_ylabel("Count")
st.pyplot(fig1)
plt.close(fig1)

# =====================================================
# Graph 2
# =====================================================

st.subheader("⭐ Top 10 Ratings")

fig2, ax2 = plt.subplots(figsize=(8,4))

df["rating"].value_counts().head(10).plot(
    kind="bar",
    ax=ax2,
    color="orange"
)

ax2.set_xlabel("Rating")
ax2.set_ylabel("Count")
ax2.tick_params(axis='x', rotation=45)

st.pyplot(fig2)
plt.close(fig2)

# =====================================================
# Graph 3
# =====================================================

st.subheader("🌍 Top 10 Countries")

fig3, ax3 = plt.subplots(figsize=(10,4))

df["country"].value_counts().head(10).plot(
    kind="bar",
    ax=ax3,
    color="green"
)

ax3.set_xlabel("Country")
ax3.set_ylabel("Count")
ax3.tick_params(axis='x', rotation=45)

st.pyplot(fig3)
plt.close(fig3)

# =====================================================
# Graph 4
# =====================================================

st.subheader("📅 Content Released by Year")

fig4, ax4 = plt.subplots(figsize=(10,4))

df["release_year"].value_counts().sort_index().plot(
    ax=ax4,
    color="red"
)

ax4.set_xlabel("Release Year")
ax4.set_ylabel("Count")

st.pyplot(fig4)
plt.close(fig4)

# =====================================================
# Graph 5
# =====================================================

st.subheader("🎭 Top 10 Genres")

fig5, ax5 = plt.subplots(figsize=(10,4))

df["listed_in"].value_counts().head(10).plot(
    kind="bar",
    ax=ax5,
    color="purple"
)

ax5.set_xlabel("Genre")
ax5.set_ylabel("Count")
ax5.tick_params(axis='x', rotation=90)

st.pyplot(fig5)
plt.close(fig5)

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.markdown("### ✅ Project Completed Successfully")
st.write("Created using Python, Pandas, Matplotlib, Seaborn & Streamlit.")