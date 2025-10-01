import requests

def fetch_latest_news(api_key, query="", page_size=20):
    url = (
        f"https://newsapi.org/v2/everything?"
        f"q={query if query else 'news'}&"
        f"sortBy=publishedAt&"
        f"language=en&"
        f"pageSize={page_size}&"
        f"apiKey={api_key}"
    )
    response = requests.get(url)
    if response.status_code == 200:
        articles = response.json().get("articles", [])
        return [
            {
                "title": art["title"],
                "content": art["content"] or art["description"] or ""
            }
            for art in articles if art["content"] or art["description"]
        ]
    else:
        print("❌ Failed to fetch news:", response.status_code)
        return []
