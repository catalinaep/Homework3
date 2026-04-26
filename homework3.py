from collections import deque
import time
import tracemalloc

#function to build adjacency list
def build_adj_list(edges, directed=False):
    adj = {}
    for u, v in edges:
        adj.setdefault(u, []).append(v)
        if not directed:
            adj.setdefault(v, []).append(u)
    return adj


#function to build adjacency matrix
def build_adj_matrix(vertices, edges, directed=False):
    index = {v: i for i, v in enumerate(vertices)}
    n = len(vertices)
    matrix = [[0]*n for _ in range(n)]

    for u, v in edges:
        i, j = index[u], index[v]
        matrix[i][j] = 1
        if not directed:
            matrix[j][i] = 1

    return matrix, index


#bfs list version
def bfs(adj, start, target):
    visited = set()
    queue = deque([(start, [start])])
    nodes_visited = 0

    while queue:
        node, path = queue.popleft()
        nodes_visited += 1

        if node == target:
            return path, nodes_visited

        if node not in visited:
            visited.add(node)
            for nei in adj.get(node, []):
                queue.append((nei, path + [nei]))

    return None, nodes_visited


#dfs list version
def dfs(adj, start, target):
    visited = set()
    stack = [(start, [start])]
    nodes_visited = 0

    while stack:
        node, path = stack.pop()
        nodes_visited += 1

        if node == target:
            return path, nodes_visited

        if node not in visited:
            visited.add(node)
            for nei in adj.get(node, []):
                stack.append((nei, path + [nei]))

    return None, nodes_visited


#bfs matrix version
def bfs_matrix(matrix, index, start, target):
    reverse_index = {i: v for v, i in index.items()}

    visited = set()
    queue = deque([(index[start], [start])])
    nodes_visited = 0

    while queue:
        node_i, path = queue.popleft()
        node = reverse_index[node_i]
        nodes_visited += 1

        if node == target:
            return path, nodes_visited

        if node_i not in visited:
            visited.add(node_i)
            for nei_i, connected in enumerate(matrix[node_i]):
                if connected == 1:
                    nei = reverse_index[nei_i]
                    queue.append((nei_i, path + [nei]))

    return None, nodes_visited


#dfs matrix version
def dfs_matrix(matrix, index, start, target):
    reverse_index = {i: v for v, i in index.items()}

    visited = set()
    stack = [(index[start], [start])]
    nodes_visited = 0

    while stack:
        node_i, path = stack.pop()
        node = reverse_index[node_i]
        nodes_visited += 1

        if node == target:
            return path, nodes_visited

        if node_i not in visited:
            visited.add(node_i)
            for nei_i, connected in enumerate(matrix[node_i]):
                if connected == 1:
                    nei = reverse_index[nei_i]
                    stack.append((nei_i, path + [nei]))

    return None, nodes_visited



def measure_time(func, *args):
    times = []
    for _ in range(5):
        start = time.time()
        func(*args)
        end = time.time()
        times.append(end - start)
    return (sum(times) / 5) * 1000  # ms


def measure_memory(func, *args):
    tracemalloc.start()
    func(*args)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak



edges_a = [
    (0,1),(0,5),(0,7),(0,8),
    (1,2),(1,3),(1,4),
    (3,5),
    (5,7),
    (8,10),
    (4,6),
    (6,9),(6,11)
]

vertices_a = list(range(12))



edges_b = [
    ("A","B"), ("A","C"),
    ("B","D"),
    ("C","D"),
    ("D","E"),
    ("E","F"),
    ("F","G"), ("F","H"),
    ("H","I"),
    ("I","J"),
    ("J","K"),
    ("G","K"), ("G","N"),
    ("N","L"),
    ("L","O"),
    ("F","M"),
    ("M","O")
]

vertices_b = list(set([v for edge in edges_b for v in edge]))


def main():
    print("\nGraph A:")

    adj_a = build_adj_list(edges_a, directed=False)
    matrix_a, index_a = build_adj_matrix(vertices_a, edges_a, directed=False)

    # List
    bfs_path_a_list, bfs_nodes_a_list = bfs(adj_a, 0, 7)
    dfs_path_a_list, dfs_nodes_a_list = dfs(adj_a, 0, 7)

    # Matrix
    bfs_path_a_matrix, bfs_nodes_a_matrix = bfs_matrix(matrix_a, index_a, 0, 7)
    dfs_path_a_matrix, dfs_nodes_a_matrix = dfs_matrix(matrix_a, index_a, 0, 7)

    #list results
    print("BFS Path (list):", bfs_path_a_list)
    print("DFS Path (list):", dfs_path_a_list)
    print("BFS Nodes (list):", bfs_nodes_a_list)
    print("DFS Nodes (list):", dfs_nodes_a_list)

    print(f"BFS Time (list): {measure_time(bfs, adj_a, 0, 7):.6f} ms")
    print(f"DFS Time (list): {measure_time(dfs, adj_a, 0, 7):.6f} ms")

    print("BFS Memory (list):", measure_memory(bfs, adj_a, 0, 7))
    print("DFS Memory (list):", measure_memory(dfs, adj_a, 0, 7))

    #matrix results
    print("\nBFS Path (matrix):", bfs_path_a_matrix)
    print("DFS Path (matrix):", dfs_path_a_matrix)
    print("BFS Nodes (matrix):", bfs_nodes_a_matrix)
    print("DFS Nodes (matrix):", dfs_nodes_a_matrix)

    print(f"BFS Time (matrix): {measure_time(bfs_matrix, matrix_a, index_a, 0, 7):.6f} ms")
    print(f"DFS Time (matrix): {measure_time(dfs_matrix, matrix_a, index_a, 0, 7):.6f} ms")

    print("BFS Memory (matrix):", measure_memory(bfs_matrix, matrix_a, index_a, 0, 7))
    print("DFS Memory (matrix):", measure_memory(dfs_matrix, matrix_a, index_a, 0, 7))


    print("\nGraph B")

    adj_b = build_adj_list(edges_b, directed=True)
    matrix_b, index_b = build_adj_matrix(vertices_b, edges_b, directed=True)

    # List
    bfs_path_b, bfs_nodes_b = bfs(adj_b, "A", "O")
    dfs_path_b, dfs_nodes_b = dfs(adj_b, "A", "O")

    # Matrix
    bfs_path_b_m, bfs_nodes_b_m = bfs_matrix(matrix_b, index_b, "A", "O")
    dfs_path_b_m, dfs_nodes_b_m = dfs_matrix(matrix_b, index_b, "A", "O")

    #list results
    print("BFS Path (list):", bfs_path_b)
    print("DFS Path (list):", dfs_path_b)
    print("BFS Nodes (list):", bfs_nodes_b)
    print("DFS Nodes (list):", dfs_nodes_b)

    print(f"BFS Time (list): {measure_time(bfs, adj_b, 'A', 'O'):.6f} ms")
    print(f"DFS Time (list): {measure_time(dfs, adj_b, 'A', 'O'):.6f} ms")

    print("BFS Memory (list):", measure_memory(bfs, adj_b, "A", "O"))
    print("DFS Memory (list):", measure_memory(dfs, adj_b, "A", "O"))

    #matrix results
    print("\nBFS Path (matrix):", bfs_path_b_m)
    print("DFS Path (matrix):", dfs_path_b_m)
    print("BFS Nodes (matrix):", bfs_nodes_b_m)
    print("DFS Nodes (matrix):", dfs_nodes_b_m)

    print(f"BFS Time (matrix): {measure_time(bfs_matrix, matrix_b, index_b, 'A', 'O'):.6f} ms")
    print(f"DFS Time (matrix): {measure_time(dfs_matrix, matrix_b, index_b, 'A', 'O'):.6f} ms")

    print("BFS Memory (matrix):", measure_memory(bfs_matrix, matrix_b, index_b, "A", "O"))
    print("DFS Memory (matrix):", measure_memory(dfs_matrix, matrix_b, index_b, "A", "O"))


if __name__ == "__main__":
    main()