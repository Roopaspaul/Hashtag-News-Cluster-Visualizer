from collections import defaultdict
from preprocessing import clean_text, extract_hashtags
from clustering import perform_clustering
from visualize import build_graph, visualize_graph
from news_fetcher import fetch_latest_news
from openai import OpenAI, RateLimitError, OpenAIError

import openai  # For exception handling

def generate_summary(articles, client, batch_size=3):
    summaries = []
    for i in range(0, len(articles), batch_size):
        batch = articles[i:i+batch_size]
        prompt = "Summarize the following articles:\n\n"
        for idx, article in enumerate(batch, 1):
            content = str(article) if article else ""
            prompt += f"Article {idx}: {content}\n"
        try:
            response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
            )
            summaries.append(response.choices[0].message.content.strip())
        except RateLimitError:
            print("⚠️ API quota exceeded. Skipping remaining summaries.")
            summaries.append("Summary unavailable due to quota limits.")
            break
        except OpenAIError as e:
            print(f"⚠️ OpenAI error: {e}")
            summaries.append("Summary generation failed due to API error.")

            break
        except openai.OpenAIError as e:
            print(f"⚠️ OpenAI error: {e}")
            summaries.append("Summary generation failed due to API error.")
    return "\n\n".join(summaries)


def main():
    api_key = ""      # 🔑 Replace with your NewsAPI key
    openai_key = ""   # 🔑 Replace with your OpenAI key

    print("🌐 Fetching latest news across all domains...")
    news_data = fetch_latest_news(api_key, query="", page_size=20)

    if not news_data:
        print("No news data found.")
        return

    contents = [clean_text(item.get('content', '')) for item in news_data]

    print("🔍 Extracting hashtags...")
    for i, article in enumerate(news_data):
        hashtags = extract_hashtags(article.get('content', ''))
        print(f"\n📰 Article {i+1}: {article.get('title', 'No Title')}")
        print("📌 Hashtags:", ", ".join(hashtags) if hashtags else "No hashtags found")

    print("\n🤖 Performing clustering...")
    labels = perform_clustering(contents)

    print("🧠 Building hashtag graph...")
    G = build_graph(news_data, labels, extract_hashtags)

    print("📊 Visualizing graph...")
    visualize_graph(G)

    # -------- GenAI Step --------
    print("\n📝 Generating AI summaries for clusters...")
    clustered_articles = defaultdict(list)
    for idx, label in enumerate(labels):
        clustered_articles[label].append(contents[idx])

    client = OpenAI(api_key=openai_key)

    for cluster_id, articles in clustered_articles.items():
        summary = generate_summary(articles, client)
        print(f"\nCluster {cluster_id} Summary:\n{summary}")


if __name__ == '__main__':
    main()