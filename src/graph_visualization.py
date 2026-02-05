import networkx as nx
import matplotlib.pyplot as plt

# Transition probabilities for each graph
probabilites_list = [
     [0.53, 0, 0.18, 0.12, 0, 0.17],
    [0.19, 0.12, 0.06, 0.12, 0.38, 0.13],
    [0.46, 0.14, 0.21, 0.07, 0, 0.12],
    [0.75, 0, 0, 0.25, 0, 0],
    [0.2, 0.6, 0.1, 0, 0.1, 0],
    [0.33 ,0.67, 0, 0, 0, 0]
]

# Create and plot the 6 graphs
for i, probabilites in enumerate(probabilites_list):
    # Create a directed graph
    G = nx.DiGraph()

    # Add a single node
    G.add_node("S")

    # Add edges with probabilities
    for j in range(6):
        G.add_edge("S", f"A{j+1}", weight=probabilites[j])
    # Plot the graph
    plt.figure()
    pos = nx.circular_layout(G)
    nx.draw(G, pos, with_labels=True, node_size=2000, node_color="skyblue", font_size=10, font_weight="bold")
    edge_labels = {(u, v): f"{d['weight']}" for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title(f"Graphe {i+1}")
    plt.show()
