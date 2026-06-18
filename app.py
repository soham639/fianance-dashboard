
import streamlit as st
from rss_fetcher import fetch_news
from sector_classifier import classify_news, get_special_tabs

st.set_page_config(page_title="Finance Dashboard", layout="wide")

st.markdown("""
<style>
.block-container {padding-top: 1rem; padding-bottom: 1rem;}
div[data-testid="stVerticalBlock"] {gap: 0.5rem;}
</style>
""", unsafe_allow_html=True)

st.title("📈 Finance Dashboard")

if st.button("🔄 Refresh News"):
    st.rerun()

news = fetch_news()
classified = classify_news(news)
special = get_special_tabs(news)

search = st.text_input("🔍 Search Company or News")

total_news = len(news)
banking_count = len(classified.get("🏦 Banking", []))
it_count = len(classified.get("💻 IT", []))

c1, c2, c3 = st.columns(3)
c1.metric("🏦 Banking", banking_count)
c2.metric("💻 IT", it_count)
c3.metric("📈 Total", total_news)

sector_options = [
    "🔥 Top News",
    "🏛️ RBI & Government",
    "📅 Earnings",
    "💸 Dividends",
] + list(classified.keys())

selected = st.selectbox("Choose Sector", sector_options)

articles = special.get(selected, classified.get(selected, []))

if search:
    articles = [a for a in articles if search.lower() in a["title"].lower()]

col1, col2 = st.columns(2)

for idx, article in enumerate(articles):
    target = col1 if idx % 2 == 0 else col2

    with target:
        with st.container(border=True):
            st.subheader(article["title"])
            st.caption(article.get("published", ""))
            st.link_button("📖 Read Full Article", article["link"])
