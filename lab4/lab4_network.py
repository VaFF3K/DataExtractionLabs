import networkx as nx
from networkx.algorithms import community
import matplotlib.pyplot as plt

print("--- Етап 6: Виявлення спільнот у мережі ---")

# Завантаження тестового графу (соціальна мережа клубу карате)
G = nx.karate_club_graph()

# Знаходимо спільноти (кластери) за допомогою алгоритму жадібної модулярності
communities = list(community.greedy_modularity_communities(G))

print(f"У мережі виявлено {len(communities)} кластери (спільноти).")
for i, comm in enumerate(communities):
    print(f"Спільнота {i+1}: {len(comm)} учасників")

# Візуалізація графу та спільнот
plt.figure(figsize=(8, 6))
pos = nx.spring_layout(G)
colors = ['red', 'blue', 'green']

for i, comm in enumerate(communities):
    nx.draw_networkx_nodes(G, pos, nodelist=list(comm), node_color=colors[i], label=f'Спільнота {i+1}')
    
nx.draw_networkx_edges(G, pos, alpha=0.5)
plt.title("Асоціативна кластеризація: Мережа зв'язків")
plt.legend()
plt.show()