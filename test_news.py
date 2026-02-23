from src.tools.news_search import news_search
from src.tools.web_search import web_search
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def news_agent(state):
    """
    News agent with web-agent fallback and debug prompt:
    1. Tries NewsData.io first.
    2. If no relevant articles found, uses web_agent.
    3. Summarizes articles or web results using GROQ LLM.
    4. Debug prompt prints useful info.
    """
    user_input = state.get("user_input", "").strip()
    query_lower = user_input.lower()

    # Step 1: Try NewsData.io
    news = news_search(user_input=user_input)
    source_used = "NewsData.io"

    # Step 2: Fallback if NewsData.io returned nothing or irrelevant content
    if ("No news articles found" in news
        or "Error fetching news" in news
        or query_lower not in news.lower()):  # relevance check
        print("News agent fallback: Using web_agent because NewsData.io returned irrelevant or no articles.")
        news = web_search(user_input)
        source_used = "web_agent"

    # ---------------- Debug Prompt ----------------
    debug_prompt = f"""
[DEBUG INFO]
User Input: {user_input}
Source Used: {source_used}
Content Sent to GROQ LLM:
{news}
------------------------------------------------
"""
    print(debug_prompt)

    # Step 3: Prepare system prompt for GROQ LLM
    system_prompt = f"""
You are a helpful assistant. Summarize and answer questions based on the following news articles or search results:
{news}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ]
        )
        answer = response.choices[0].message.content
    except Exception as e:
        answer = f"Error generating summary: {e}"

    return {
        "messages": [{"role": "assistant", "content": answer}],
        "response": answer
    }

# ---------------- Test Block ----------------
if __name__ == "__main__":
    test_queries = [
        "latest Cricket T20",
        "latest sports news",
        "latest entertainment news",
        "AI breakthroughs"
    ]

    for query in test_queries:
        print("\n" + "="*60)
        print(f"Testing query: {query}")
        result = news_agent({"user_input": query})
        print("Agent Response:\n")
        print(result["response"])
        print("="*60 + "\n")