# Hashtag-News-Cluster-Visualizer


A Python project that fetches the latest news, extracts hashtags, performs clustering, and visualizes results as an interactive graph.  
It also uses **OpenAI** to generate cluster-based summaries for easier understanding.

---

## 🚀 Features
- Fetches live news data using NewsAPI  
- Preprocesses and cleans text  
- Extracts hashtags automatically  
- Performs clustering on news articles  
- Builds and visualizes hashtag–news networks with `networkx` and `matplotlib`  
- Generates AI-powered summaries with OpenAI  

---

## ⚙️ Installation

bash
git clone https://github.com/your-username/hashtag-news-cluster-visualizer.git
cd hashtag-news-cluster-visualizer
pip install -r requirements.txt
▶️ Usage

Get your NewsAPI key and OpenAI API key.

Add them inside app.py.

Run:
python app.py
📊 Example Workflow

Fetch latest news

Extract hashtags from content

Cluster articles into groups

Build a graph of hashtags vs news

Visualize results and generate summaries

📸 Screenshots
Example Graph

Cluster Summary

(Add your own screenshots in the assets/ folder for better visualization)

📦 Project Structure
.
├── app.py               # Main application
├── preprocessing.py     # Cleaning & hashtag extraction
├── clustering.py        # Clustering logic
├── visualize.py         # Graph builder & visualizer
├── news_fetcher.py      # Fetches latest news
├── requirements.txt     # Dependencies
├── assets/              # Images/screenshots
└── README.md            # Documentation

🧩 Dependencies

requests

networkx

matplotlib

scikit-learn

openai
