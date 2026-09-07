from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()


def tavily_search(query):
    try:
        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            return "Tavily API key not found."

        # Create a fresh client for each request
        client = TavilyClient(api_key=api_key)

        response = client.search(
            query=query,
            max_results=5
        )

        results = []

        for i, r in enumerate(response.get("results", []), 1):
            title = r.get("title", "Unknown")
            url = r.get("url", "")
            snippet = r.get("content", "").strip()

            if len(snippet) > 300:
                snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

            results.append(
                f"{i}. **{title}**\n"
                f"   {url}\n"
                f"   {snippet}"
            )

        if not results:
            return "No hotel information found."

        return "\n\n".join(results)

    except Exception as e:
        print(f"Tavily error: {e}")
        return f"Hotel search temporarily failed: {e}"
    
    
    