# Informed Search — Greedy Best-First, A*, and 8-Puzzle Heuristics

## 1. Core Concept
Informed search uses a heuristic function $h(n) \ge 0$ (with $h(\text{goal}) = 0$) to estimate the remaining cost from state $n$ to the goal instead of exploring blindly in all directions.

## 2. Strategies Compared
| Algorithm | Evaluation Function | Complete? | Optimal? | Primary Trade-off |
| :--- | :---: | :---: | :---: | :--- |
| **Greedy Best-First** | $f(n) = h(n)$ | Yes (with expanded set on finite graphs) | No | Fast in practice, but ignores path cost $g(n)$ |
| **A\* Search** | $f(n) = g(n) + h(n)$ | Yes (finite branching, positive step costs) | Yes (when $h$ is admissible/consistent) | Optimal and guided, but memory usage can grow large |

## 3. Heuristics & Admissibility
- **Admissibility:** $h(n) \le h^*(n)$ for every state $n$, where $h^*(n)$ is the true remaining optimal cost. Overestimating $h(n)$ can sacrifice optimality.
- **Consistency (Monotonicity):** $h(n) \le c(n, n') + h(n')$.
- **8-Puzzle Heuristics:**
  - $h_1(n)$ (Misplaced tiles / Hamming on tiles $1\dots 8$): counts tiles not in their goal cell (excludes blank so a single move cannot drop count by 2).
  - $h_2(n)$ (Manhattan distance): $\sum |r - r_{\text{goal}}| + |c - c_{\text{goal}}|$. Since $h_2(n) \ge h_1(n)$ and both are admissible, $h_2$ dominates $h_1$ and expands fewer or equal nodes.

## 4. Application Areas
- Route planning and GPS navigation ($h = \text{straight-line distance} / \text{top speed}$).
- Game character pathfinding and robotics motion planning.
- Puzzle solvers (8-puzzle, 15-puzzle, Rubik's cube) and memory-bounded variants (IDA\*, Weighted A\*, Beam Search).
