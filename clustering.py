from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

def perform_clustering(docs, num_clusters=3):
    vectorizer = TfidfVectorizer(stop_words='english')
    X = vectorizer.fit_transform(docs)

    model = KMeans(n_clusters=num_clusters, random_state=42)
    labels = model.fit_predict(X)

    return labels
