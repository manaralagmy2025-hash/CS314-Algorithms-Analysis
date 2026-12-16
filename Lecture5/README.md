# Greedy Algorithms — Worked Examples & Project Ideas

## 1. Core Greedy Rule
1. **Choose:** Pick the locally best option according to a defined greedy criterion.
2. **Commit:** Make the decision final without backtracking.
3. **Repeat:** Solve the remaining subproblem until completion.

Greedy algorithms are guaranteed optimal only when both the **greedy-choice property** and **optimal substructure** hold.

## 2. Algorithms Covered & Complexity
| Problem / Algorithm | Greedy Rule | Time Complexity | Key Result / Note |
| :--- | :--- | :---: | :--- |
| **Activity Selection** | Earliest finish time first | $\Theta(n \log n)$ | Maximizes non-overlapping intervals on one resource |
| **Fractional Knapsack** | Highest value-to-weight ratio ($v/w$) | $\Theta(n \log n)$ | Optimal for divisible items; fails on 0/1 items |
| **Huffman Coding** | Merge two lowest frequencies | $O(n \log n)$ | Prefix-free variable-length compression codes |
| **Optimal Merge Patterns** | Merge two smallest file/sheet sizes | $O(n \log n)$ | Minimizes total copying cost ($x + y$ per merge) |
| **Kruskal's MST** | Lightest edge without forming a cycle | $O(E \log V)$ | Uses Disjoint Set (Union-Find) for cycle check |
| **Dijkstra's Shortest Path** | Settle closest unsettled vertex | $O((V + E) \log V)$ | Requires non-negative edge weights |

## 3. Course Project Directions (From Lecture)
- **Scheduling:** Smart Hall Booking, Exam Room Scheduler, Lab Device Reservation.
- **Resource Division:** Smart Study Planner, Budget Splitter, Bulk Cargo Loader.
- **Compression & Merging:** Huffman Tree Visualizer, Chat/IoT Compressor, Grade Sheets Combiner, External Sort Tool.
- **Network & Routing:** Campus Cabling Planner (MST) and Campus Navigator / Metro Route Finder (Dijkstra).
