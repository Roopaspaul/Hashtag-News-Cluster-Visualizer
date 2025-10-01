import networkx as nx
import matplotlib.pyplot as plt
import community  # python-louvain
import matplotlib.cm as cm

def build_graph(news_data, labels, hashtag_extractor):
    G = nx.Graph()

    for idx, article in enumerate(news_data):
        title = article['title']
        hashtags = hashtag_extractor(article['content'])
        cluster = labels[idx]

        G.add_node(title, type='article', cluster=cluster)

        for tag in hashtags:
            if not G.has_node(tag):
                G.add_node(tag, type='hashtag')
            G.add_edge(title, tag)

    return G

def visualize_graph(G):
    # Louvain community detection
    partition = community.best_partition(G)

    # Color map for communities
    communities = set(partition.values())
    cmap = cm.get_cmap('rainbow', max(communities) + 1)

    # Graph layout with more spacing
    pos = nx.spring_layout(G, seed=42, k=0.6)

    plt.figure(figsize=(20, 12))

    # Draw nodes by community
    for community_id in communities:
        node_list = [node for node in partition if partition[node] == community_id]
        nx.draw_networkx_nodes(
            G,
            pos,
            nodelist=node_list,
            node_size=400,  # Smaller nodes
            node_color=[cmap(community_id)],
            alpha=0.8
        )

    # Draw edges with lighter thickness
    nx.draw_networkx_edges(G, pos, alpha=0.2, width=0.5)

    # Draw labels with smaller font
    nx.draw_networkx_labels(G, pos, font_size=5)

    plt.title("Hashtag News Cluster Visualizer (with Community Detection)", fontsize=16)
    plt.axis('off')
    plt.tight_layout()
    plt.show()
