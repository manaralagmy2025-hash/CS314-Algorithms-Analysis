import heapq


# ==================== 1. 8-Puzzle Heuristics ====================
GOAL_BOARD = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0),  # 0 represents the blank tile
)

GOAL_POSITIONS = {
    GOAL_BOARD[r][c]: (r, c)
    for r in range(3)
    for c in range(3)
}


def misplaced_tiles_h1(board):
    """
    h1(n): count of tiles (1..8) not in their goal cell (excludes blank 0).
    """
    count = 0
    for r in range(3):
        for c in range(3):
            val = board[r][c]
            if val != 0 and (r, c) != GOAL_POSITIONS[val]:
                count += 1
    return count


def manhattan_distance_h2(board):
    """
    h2(n): sum of Manhattan distances |r - gr| + |c - gc| for tiles 1..8.
    """
    total = 0
    for r in range(3):
        for c in range(3):
            val = board[r][c]
            if val != 0:
                gr, gc = GOAL_POSITIONS[val]
                total += abs(r - gr) + abs(c - gc)
    return total


def get_puzzle_neighbors(board):
    """
    Generate valid neighbor boards by sliding blank (0) up, down, left, right.
    Each move has unit cost 1.
    """
    br = bc = 0
    for r in range(3):
        for c in range(3):
            if board[r][c] == 0:
                br, bc = r, c

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []
    for dr, dc in moves:
        nr, nc = br + dr, bc + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            grid = [list(row) for row in board]
            grid[br][bc], grid[nr][nc] = grid[nr][nc], grid[br][bc]
            neighbors.append(tuple(tuple(row) for row in grid))
    return neighbors


# ==================== 2. Greedy Best-First Search ====================
def greedy_best_first(start, is_goal, neighbors_fn, h_fn):
    """
    Expands node with smallest h(n) first.
    Returns (path, expanded_count).
    """
    frontier = []
    counter = 0
    heapq.heappush(frontier, (h_fn(start), counter, start))
    parent = {start: None}
    expanded = set()

    while frontier:
        _, _, current = heapq.heappop(frontier)
        if is_goal(current):
            path = []
            node = current
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return path, len(expanded)

        if current in expanded:
            continue
        expanded.add(current)

        for nxt in neighbors_fn(current):
            if nxt not in expanded and nxt not in parent:
                parent[nxt] = current
                counter += 1
                heapq.heappush(frontier, (h_fn(nxt), counter, nxt))

    return None, len(expanded)


# ==================== 3. A* Search ====================
def a_star_search(start, is_goal, weighted_neighbors_fn, h_fn):
    """
    weighted_neighbors_fn(state) -> iterable of (next_state, step_cost)
    Expands node with smallest f(n) = g(n) + h(n) first.
    Returns (path, total_cost, expanded_count).
    """
    g_cost = {start: 0}
    parent = {start: None}
    frontier = []
    counter = 0
    heapq.heappush(frontier, (h_fn(start), 0, counter, start))
    closed = set()

    while frontier:
        f_val, g_val, _, current = heapq.heappop(frontier)
        if current in closed:
            continue

        if is_goal(current):
            path = []
            node = current
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return path, g_cost[current], len(closed)

        closed.add(current)

        for nxt, step_cost in weighted_neighbors_fn(current):
            if nxt in closed:
                continue
            tentative_g = g_cost[current] + step_cost
            if nxt not in g_cost or tentative_g < g_cost[nxt]:
                g_cost[nxt] = tentative_g
                parent[nxt] = current
                counter += 1
                heapq.heappush(frontier, (tentative_g + h_fn(nxt), tentative_g, counter, nxt))

    return None, float("inf"), len(closed)


if __name__ == "__main__":
    # Graph example from lecture slides
    graph = {
        "S": [("A", 2), ("B", 2)],
        "A": [("C", 2)],
        "B": [("D", 4)],
        "C": [("G", 3)],
        "D": [("G", 5)],
        "G": [],
    }
    h_graph = {"S": 5, "A": 4, "B": 3, "C": 3, "D": 2, "G": 0}

    g_path, g_exp = greedy_best_first(
        "S",
        lambda n: n == "G",
        lambda n: [nxt for nxt, _ in graph.get(n, [])],
        lambda n: h_graph[n],
    )
    print("Greedy path on graph:", g_path, "| expanded:", g_exp)

    a_path, a_cost, a_exp = a_star_search(
        "S",
        lambda n: n == "G",
        lambda n: graph.get(n, []),
        lambda n: h_graph[n],
    )
    print("A* path on graph:", a_path, "| cost:", a_cost, "| expanded:", a_exp)

    # 8-puzzle sample state from lecture
    puzzle_start = (
        (2, 5, 3),
        (1, 7, 6),
        (4, 8, 0),
    )
    print("h1 (misplaced tiles):", misplaced_tiles_h1(puzzle_start))
    print("h2 (Manhattan distance):", manhattan_distance_h2(puzzle_start))

    p_path, p_cost, p_exp = a_star_search(
        puzzle_start,
        lambda b: b == GOAL_BOARD,
        lambda b: [(nxt, 1) for nxt in get_puzzle_neighbors(b)],
        manhattan_distance_h2,
    )
    print("A* (h2) moves to solve 8-puzzle:", p_cost, "| expanded:", p_exp, "| steps:", len(p_path) - 1)
