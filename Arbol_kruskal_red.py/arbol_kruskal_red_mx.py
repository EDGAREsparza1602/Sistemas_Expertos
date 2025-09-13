import matplotlib.pyplot as plt
import networkx as nx

# 🧩 Estructura de conjuntos disjuntos (Union-Find)
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def union(self, u, v):
        root_u = self.find(u)
        root_v = self.find(v)
        if root_u != root_v:
            if self.rank[root_u] > self.rank[root_v]:
                self.parent[root_v] = root_u
            elif self.rank[root_u] < self.rank[root_v]:
                self.parent[root_u] = root_v
            else:
                self.parent[root_v] = root_u
                self.rank[root_u] += 1

# 🌐 Algoritmo de Kruskal para árbol de mínimo o máximo costo
def kruskal_simulator(graph_edges, num_nodes, max_tree=False):
    graph_edges = sorted(graph_edges, key=lambda x: x[2], reverse=max_tree)
    uf = UnionFind(num_nodes)
    mst_edges = []
    total_cost = 0

    print(f"\nConstrucción del Árbol de {'Máximo' if max_tree else 'Mínimo'} Costo usando Kruskal:")

    for u, v, weight in graph_edges:
        if uf.find(u) != uf.find(v):
            uf.union(u, v)
            mst_edges.append((u, v, weight))
            total_cost += weight
            print(f"Añadiendo arista ({u}, {v}) con peso {weight}")

            if len(mst_edges) == num_nodes - 1:
                break

    print(f"\nCosto total del Árbol de {'Máximo' if max_tree else 'Mínimo'} Costo: {total_cost}")
    return mst_edges, total_cost

# 🗺️ Visualización con nombres de ciudades
def draw_city_graph(edges, ciudades, title, filename):
    G = nx.Graph()
    G.add_nodes_from(ciudades)
    edge_labels = {}
    for u, v, w in edges:
        G.add_edge(ciudades[u], ciudades[v], weight=w)
        edge_labels[(ciudades[u], ciudades[v])] = f"{w}"

    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_color="lightgreen", node_size=600, font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color="blue")
    plt.title(title)
    plt.savefig(filename)
    plt.show()

# 🏙️ Ejemplo de ciudades mexicanas y costos de conexión
ciudades = ["Guadalajara", "CDMX", "Monterrey", "Querétaro", "León", "Puebla"]
ciudad_idx = {nombre: idx for idx, nombre in enumerate(ciudades)}

# Enlaces posibles entre ciudades con costos estimados
enlaces = [
    ("Guadalajara", "CDMX", 4),
    ("Guadalajara", "Monterrey", 3),
    ("CDMX", "Monterrey", 1),
    ("CDMX", "Querétaro", 2),
    ("Monterrey", "Querétaro", 4),
    ("Querétaro", "León", 2),
    ("León", "Puebla", 6),
    ("Querétaro", "Puebla", 3)
]

# Convertimos los nombres en índices
edges = [(ciudad_idx[u], ciudad_idx[v], w) for u, v, w in enlaces]
num_nodes = len(ciudades)

# 🔧 Árbol de Mínimo Costo
mst_min_edges, min_cost = kruskal_simulator(edges, num_nodes, max_tree=False)
draw_city_graph(mst_min_edges, ciudades, "Red de Comunicación Óptima - Mínimo Costo", "red_minima.jpg")

# 🔧 Árbol de Máximo Costo (opcional)
mst_max_edges, max_cost = kruskal_simulator(edges, num_nodes, max_tree=True)
draw_city_graph(mst_max_edges, ciudades, "Red de Comunicación - Máximo Costo", "red_maxima.jpg")
