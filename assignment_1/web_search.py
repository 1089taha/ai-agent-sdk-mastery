import os
import asyncio
from typing import List, Dict, Any
from dotenv import load_dotenv
from agents import function_tool
from tavily import TavilyClient
from newspaper import Article

load_dotenv()
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")  # Keep as fallback

@function_tool
async def search_web(query: str, num_results: int = 5) -> str:
    """
    Search the web using Tavily API (primary) or Serper API (fallback) 
    and extract full article text using newspaper3k.

    Args:
        query (str): Search query (e.g., "Latest AI news").
        num_results (int): Number of search results to return.

    Returns:
        str: Combined string of article summaries with titles, URLs, and full text.
    """

    print("🔍 Search tool activated")

    # Try Tavily first, fallback to Serper
    if TAVILY_API_KEY:
        return await _search_with_tavily(query, num_results)
    elif SERPER_API_KEY:
        print("⚠️ Tavily not available, falling back to Serper")
        return await _search_with_serper(query, num_results)
    else:
        raise ValueError("❌ Neither TAVILY_API_KEY nor SERPER_API_KEY is set in environment variables.")

async def _search_with_tavily(query: str, num_results: int) -> str:
    """Search using Tavily API."""
    print("🔍 Using Tavily API for search")
    
    try:
        tavily_client = TavilyClient(api_key=TAVILY_API_KEY)
        
        # Perform search with Tavily
        search_results = tavily_client.search(
            query=query,
            search_depth="advanced",  # Use advanced search for better results
            max_results=num_results,
            include_domains=None,  # You can specify trusted domains if needed
            exclude_domains=["youtube.com", "tiktok.com"],  # Exclude video platforms
            include_raw_content=True  # Get full content
        )
        
        results = []
        
        for result in search_results.get("results", []):
            title = result.get("title", "No title")
            url = result.get("url", "No URL")
            content = result.get("content", "")
            raw_content = result.get("raw_content", "")
            
            # Use raw_content if available, otherwise use content
            text = raw_content if raw_content else content
            
            if not text or len(text) < 100:
                print(f"⚠️ Skipping article (too short or no content): {url}")
                continue
            
            # Truncate to prevent hitting token limits
            if len(text) > 2000:
                text = text[:2000] + "..."
            
            results.append(
                f"📰 **{title}**\n🔗 {url}\n📄 {text.strip()}"
            )
        
        if not results:
            return "⚠️ No valid articles found with sufficient content."
        
        return "\n\n" + "="*50 + "\n\n".join(results)
        
    except Exception as e:
        print(f"❌ Tavily API Error: {e}")
        if SERPER_API_KEY:
            print("🔄 Falling back to Serper API")
            return await _search_with_serper(query, num_results)
        raise

async def _search_with_serper(query: str, num_results: int) -> str:
    """Search using Serper API (fallback)."""
    print("🔍 Using Serper API for search")
    
    import requests
    
    url = "https://google.serper.dev/search"
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }
    payload = {"q": query}

    response = requests.post(url, headers=headers, json=payload)

    if response.status_code != 200:
        raise Exception(f"❌ Serper API Error: {response.status_code}, {response.text}")

    data = response.json()
    results = []

    for result in data.get("organic", [])[:num_results]:
        title = result.get("title", "No title")
        link = result.get("link", "No link")

        try:
            article = Article(link)
            article.download()
            article.parse()
            text = article.text.strip()

            if len(text) < 100:
                print(f"⚠️ Skipping article (too short): {link}")
                continue

            # Truncate to prevent hitting token limits
            if len(text) > 2000:
                text = text[:2000] + "..."

            results.append(
                f"📰 **{title}**\n🔗 {link}\n📄 {text}"
            )

        except Exception as e:
            print(f"⚠️ Skipping article due to error: {e} ({link})")
            continue

    if not results:
        return "⚠️ No valid articles found or all failed to parse."

    return "\n\n" + "="*50 + "\n\n".join(results)

# Additional utility function for getting just headlines (for quick updates)
@function_tool 
async def search_headlines(query: str, num_results: int = 10) -> str:
    """
    Get just headlines and brief descriptions for quick news overview.
    
    Args:
        query (str): Search query
        num_results (int): Number of headlines to return
        
    Returns:
        str: List of headlines with brief descriptions
    """
    print("📰 Getting headlines only")
    
    if not TAVILY_API_KEY:
        raise ValueError("❌ TAVILY_API_KEY required for headlines search")
    
    try:
        tavily_client = TavilyClient(api_key=TAVILY_API_KEY)
        
        search_results = tavily_client.search(
            query=query,
            search_depth="basic",
            max_results=num_results,
            include_raw_content=False
        )
        
        headlines = []
        for i, result in enumerate(search_results.get("results", []), 1):
            title = result.get("title", "No title")
            url = result.get("url", "")
            snippet = result.get("content", "")[:150] + "..." if result.get("content") else ""
            
            headlines.append(f"{i}. **{title}**\n   {snippet}\n   🔗 {url}")
        
        return "\n\n".join(headlines) if headlines else "⚠️ No headlines found."
        
    except Exception as e:
        print(f"❌ Headlines search error: {e}")
        return f"❌ Error fetching headlines: {str(e)}"