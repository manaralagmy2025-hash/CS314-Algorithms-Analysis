import heapq


# ==================== Project 1: Smart Hall Booking ====================
def smart_hall_booking(requests):
    """
    Input: list of (lecture_name, start_hour, finish_hour)
    Output: maximum non-overlapping bookings in one hall
    """
    ordered = sorted(requests, key=lambda r: r[2])
    booked = []
    last_end = float("-inf")

    for name, start, finish in ordered:
        if start >= last_end:
            booked.append((name, start, finish))
            last_end = finish

    return booked


# ==================== Project 2: Smart Study Planner ====================
def smart_study_planner(topics, total_hours):
    """
    Input: topics as list of (topic_name, hours, marks), total_hours available
    Output: (max_marks, study_plan)
    """
    ranked = sorted(topics, key=lambda t: t[2] / t[1], reverse=True)
    left = total_hours
    total_marks = 0.0
    plan = []

    for name, hours, marks in ranked:
        if left <= 0:
            break
        take = min(hours, left)
        rate = marks / hours
        earned = take * rate
        total_marks += earned
        left -= take
        plan.append({"topic": name, "hours_allocated": take, "marks_gained": round(earned, 2)})

    return round(total_marks, 2), plan


# ==================== Project 3: Grade Sheets Combiner ====================
def grade_sheets_combiner(sheet_sizes):
    """
    Input: list of page counts for each sheet
    Output: (min_copy_cost, merge_steps)
    """
    heap = list(sheet_sizes)
    heapq.heapify(heap)
    total_cost = 0
    steps = []

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total_cost += cost
        steps.append((a, b, cost))
        heapq.heappush(heap, cost)

    return total_cost, steps


# ==================== Project 4: Campus Cabling Planner ====================
class UnionFind:
    def __init__(self, nodes):
        self.parent = {n: n for n in nodes}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.parent[rb] = ra
        return True


def campus_cabling_planner(buildings, cables):
    """
    Input: buildings list, cables as list of (u, v, cost)
    Output: (min_cable_cost, selected_cables)
    """
    uf = UnionFind(buildings)
    selected = []
    total_cost = 0

    for u, v, cost in sorted(cables, key=lambda c: c[2]):
        if uf.union(u, v):
            selected.append((u, v, cost))
            total_cost += cost

    return total_cost, selected


# ==================== Project 5: Campus Navigator ====================
def campus_navigator(adj_map, start, target):
    """
    Input: adj_map {building: [(neighbor, distance), ...]}, start, target
    Output: (shortest_distance, path)
    """
    dist = {node: float("inf") for node in adj_map}
    prev = {node: None for node in adj_map}
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        cur_d, u = heapq.heappop(pq)
        if u == target:
            break
        if cur_d > dist[u]:
            continue
        for v, w in adj_map.get(u, []):
            nd = cur_d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))

    path = []
    cur = target
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()

    return dist[target], path


if __name__ == "__main__":
    # 1. Smart Hall Booking
    hall_reqs = [("Alg", 8, 10), ("DB", 9, 11), ("OS", 10, 12), ("AI", 11, 13), ("Sec", 12, 14)]
    print("Smart Hall Booking:", smart_hall_booking(hall_reqs))

    # 2. Smart Study Planner
    study_topics = [("A", 6, 66), ("B", 5, 50), ("C", 5, 45)]
    print("Smart Study Planner:", smart_study_planner(study_topics, 10))

    # 3. Grade Sheets Combiner
    print("Grade Sheets Combiner:", grade_sheets_combiner([4, 6, 9, 2, 3]))

    # 4. Campus Cabling Planner
    blds = ["A", "B", "C", "D", "E", "F"]
    cbls = [("A", "B", 4), ("A", "C", 3), ("B", "C", 2), ("B", "D", 7), ("C", "D", 5), ("C", "E", 8), ("D", "E", 2), ("D", "F", 6), ("E", "F", 3)]
    print("Campus Cabling Planner:", campus_cabling_planner(blds, cbls))

    # 5. Campus Navigator
    campus_map = {
        "A": [("B", 4), ("C", 3)],
        "B": [("A", 4), ("C", 2), ("D", 7)],
        "C": [("A", 3), ("B", 2), ("D", 5), ("E", 8)],
        "D": [("B", 7), ("C", 5), ("E", 2), ("F", 6)],
        "E": [("C", 8), ("D", 2), ("F", 3)],
        "F": [("D", 6), ("E", 3)],
    }
    print("Campus Navigator (A -> F):", campus_navigator(campus_map, "A", "F"))
