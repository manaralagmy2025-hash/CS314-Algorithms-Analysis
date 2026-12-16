import heapq


# ==================== 1. Activity Selection ====================
def activity_selection(activities):
    """
    activities: list of tuples (name, start, finish)
    Greedy rule: sort by finish time (earliest finish first).
    """
    sorted_acts = sorted(activities, key=lambda x: x[2])
    selected = []
    last_finish = float("-inf")

    for name, start, finish in sorted_acts:
        if start >= last_finish:
            selected.append((name, start, finish))
            last_finish = finish

    return selected


# ==================== 2. Fractional Knapsack ====================
def fractional_knapsack(items, capacity):
    """
    items: list of tuples (name, weight, value)
    Greedy rule: sort by value/weight ratio descending.
    """
    ranked = sorted(items, key=lambda x: x[2] / x[1], reverse=True)
    remaining = capacity
    total_value = 0.0
    plan = []

    for name, weight, value in ranked:
        if remaining <= 0:
            break
        take_weight = min(weight, remaining)
        ratio = value / weight
        gained = take_weight * ratio
        total_value += gained
        remaining -= take_weight
        plan.append((name, take_weight, round(gained, 2)))

    return round(total_value, 2), plan


# ==================== 3. Huffman Coding ====================
class HuffmanNode:
    def __init__(self, freq, symbol=None, left=None, right=None):
        self.freq = freq
        self.symbol = symbol
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_codes(freq_map):
    """
    freq_map: dict {symbol: frequency}
    Greedy rule: repeatedly merge the two lowest-frequency nodes.
    """
    if not freq_map:
        return {}
    if len(freq_map) == 1:
        only_sym = next(iter(freq_map))
        return {only_sym: "0"}

    heap = [HuffmanNode(freq, sym) for sym, freq in freq_map.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = HuffmanNode(left.freq + right.freq, left=left, right=right)
        heapq.heappush(heap, merged)

    root = heap[0]
    codes = {}

    def generate_codes(node, current_code):
        if node is None:
            return
        if node.symbol is not None:
            codes[node.symbol] = current_code
            return
        generate_codes(node.left, current_code + "0")
        generate_codes(node.right, current_code + "1")

    generate_codes(root, "")
    return codes


# ==================== 4. Optimal Merge Patterns ====================
def optimal_merge_cost(file_sizes):
    """
    file_sizes: list of integers representing file/sheet sizes.
    Greedy rule: always merge the two smallest sizes first.
    """
    if len(file_sizes) <= 1:
        return 0, []

    heap = list(file_sizes)
    heapq.heapify(heap)
    total_cost = 0
    steps = []

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        merge_cost = first + second
        total_cost += merge_cost
        steps.append((first, second, merge_cost))
        heapq.heappush(heap, merge_cost)

    return total_cost, steps


# ==================== 5. Kruskal's MST ====================
class DisjointSet:
    def __init__(self, nodes):
        self.parent = {n: n for n in nodes}
        self.rank = {n: 0 for n in nodes}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
        elif self.rank[ra] > self.rank[rb]:
            self.parent[rb] = ra
        else:
            self.parent[rb] = ra
            self.rank[ra] += 1
        return True


def kruskal_mst(nodes, edges):
    """
    edges: list of tuples (u, v, weight)
    Greedy rule: pick lightest edge that does not form a cycle.
    """
    dsu = DisjointSet(nodes)
    mst_edges = []
    total_cost = 0

    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.union(u, v):
            mst_edges.append((u, v, w))
            total_cost += w

    return total_cost, mst_edges


# ==================== 6. Dijkstra's Shortest Path ====================
def dijkstra_shortest_paths(graph, start):
    """
    graph: dict {u: [(v, weight), ...]} with non-negative weights.
    Greedy rule: always settle the closest unsettled vertex.
    """
    dist = {node: float("inf") for node in graph}
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        curr_d, u = heapq.heappop(pq)
        if curr_d > dist[u]:
            continue
        for v, w in graph.get(u, []):
            new_d = curr_d + w
            if new_d < dist[v]:
                dist[v] = new_d
                heapq.heappush(pq, (new_d, v))

    return dist


def run_demos():
    lectures = [
        ("a1", 8, 10), ("a2", 9, 11), ("a3", 10, 12), ("a4", 11, 13),
        ("a5", 12, 14), ("a6", 9, 14), ("a7", 13, 16), ("a8", 14, 16),
    ]
    print("1. Activity Selection:", activity_selection(lectures))

    topics = [("A", 6, 66), ("B", 5, 50), ("C", 5, 45)]
    print("2. Fractional Knapsack (10h):", fractional_knapsack(topics, 10))

    freqs = {"L": 40, "B": 25, "S": 15, "Q": 12, "X": 8}
    print("3. Huffman Codes:", build_huffman_codes(freqs))

    sheets = [4, 6, 9, 2, 3]
    print("4. Optimal Merge Cost:", optimal_merge_cost(sheets))

    buildings = ["A", "B", "C", "D", "E", "F"]
    cables = [
        ("A", "B", 4), ("A", "C", 3), ("B", "C", 2),
        ("B", "D", 7), ("C", "D", 5), ("C", "E", 8),
        ("D", "E", 2), ("D", "F", 6), ("E", "F", 3),
    ]
    print("5. Kruskal MST:", kruskal_mst(buildings, cables))

    campus_graph = {
        "A": [("B", 4), ("C", 3)],
        "B": [("A", 4), ("C", 2), ("D", 7)],
        "C": [("A", 3), ("B", 2), ("D", 5), ("E", 8)],
        "D": [("B", 7), ("C", 5), ("E", 2), ("F", 6)],
        "E": [("C", 8), ("D", 2), ("F", 3)],
        "F": [("D", 6), ("E", 3)],
    }
    print("6. Dijkstra from A:", dijkstra_shortest_paths(campus_graph, "A"))


if __name__ == "__main__":
    run_demos()
