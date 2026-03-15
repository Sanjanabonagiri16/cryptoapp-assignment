import streamlit as st
import requests
import json
from openai import OpenAI

# Page Config
st.set_page_config(page_title="AI Viral Crypto Content Generator", page_icon="🚀", layout="wide")

st.title("🚀 AI Viral Crypto Content Generator")
st.markdown("""
Welcome to the AI Viral Crypto Content Generator! 
This tool automatically fetches trending posts from **r/CryptoCurrency**, identifies viral patterns, and uses an LLM to generate content ideas for your Instagram Reels, YouTube videos, and Twitter threads.
""")

# Sidebar settings
st.sidebar.header("⚙️ Configuration")
api_provider = st.sidebar.selectbox("Select API Provider", ["Groq (Free & Fast)", "OpenAI"])
api_key = st.sidebar.text_input(f"Enter your {api_provider} API Key", type="password")

if api_provider == "Groq (Free & Fast)":
    st.sidebar.markdown("[Get a free Groq API Key here](https://console.groq.com/keys)")
    base_url = "https://api.groq.com/openai/v1"
    model = "llama-3.1-8b-instant"
else:
    st.sidebar.markdown("[Get an OpenAI API Key here](https://platform.openai.com/api-keys)")
    base_url = "https://api.openai.com/v1"
    model = "gpt-3.5-turbo"

st.sidebar.markdown("""
---
**Assignment Details:**
- **Source**: Reddit (`r/CryptoCurrency`)
- **Output**: 5 Reels, 3 YouTube Videos, 3 Twitter Threads
- **Bonus**: Script outlines & trending Web3 topics
""")

def fetch_reddit_data():
    """
    Connects to the Reddit API (r/CryptoCurrency) to scrape currently trending "hot" posts 
    and extracts high engagement metrics.
    """
    url = "https://www.reddit.com/r/CryptoCurrency/hot.json?limit=15"
    headers = {"User-Agent": "macOS:crypto-content-gen:v1.0 (by /u/AI_Agent)"}
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        posts = []
        for child in data.get('data', {}).get('children', []):
            post_data = child.get('data', {})
            if post_data.get('stickied', False):
                continue
            posts.append({
                "title": post_data.get('title', ''),
                "upvotes": post_data.get('score', 0),
                "comments": post_data.get('num_comments', 0),
                "content": post_data.get('selftext', '')[:500]
            })
        return posts
    except Exception as e:
        st.error(f"Error fetching Reddit data: {e}")
        return []

def generate_content(posts, client, model_name):
    """
    Takes raw Reddit post data, formats it into context, and prompts an LLM 
    to analyze patterns and generate viral content ideas based on trending narratives.
    """
    context_text = "\n\n".join([f"Title: {p['title']}\nUpvotes: {p['upvotes']}\nComments: {p['comments']}\nContent: {p['content']}" for p in posts])
    
    prompt = f"""
You are an expert AI content strategist for viral crypto media. 

Below is a list of currently trending topics and highly engaged posts from the cryptocurrency community:
---
{context_text}
---

Your task:
1. Identify Patterns: Identify trending crypto narratives, popular topics, and structures from the provided data. Give a brief summary.
2. Generate Viral Ideas: Create exactly the following based on these trends:
   - 5 viral Instagram reel ideas
   - 3 YouTube video ideas
   - 3 Twitter thread ideas
   Each idea MUST include:
   - Hook
   - Topic
   - Angle or storyline
3. Bonus Insights: Provide a list of "Trending Web3 Topics" and suggest 2-3 "Short Script Outlines" for the best ideas.

Format your output beautifully in Markdown.
"""
    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": "You are a world-class crypto content strategist."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        st.error(f"Error generating content: {e}")
        return None

if st.button("Fetch Data & Generate Viral Ideas 🚀"):
    if not api_key:
        st.warning("⚠️ Please enter your API Key in the sidebar to generate content.")
    else:
        with st.spinner("Fetching trending data from Reddit..."):
            reddit_posts = fetch_reddit_data()
        
        if reddit_posts:
            st.success(f"Successfully fetched top {len(reddit_posts)} viral posts from Reddit!")
            with st.expander("View Collected Raw Data"):
                st.json(reddit_posts)
            
            with st.spinner(f"Analyzing patterns and generating content ideas via {api_provider}..."):
                client = OpenAI(api_key=api_key, base_url=base_url)
                result = generate_content(reddit_posts, client, model)
                
            if result:
                st.success("Content Generation Complete!")
                st.markdown("---")
                st.markdown(result)
                
                # Provide a download button
                st.download_button(
                    label="Download Report as Markdown",
                    data=result,
                    file_name="viral_crypto_ideas.md",
                    mime="text/markdown"
                )
