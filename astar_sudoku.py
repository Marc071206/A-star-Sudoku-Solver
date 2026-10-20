import heapq
import time
import copy

GRID_SIZE = 9
BOX_SIZE = 3



def print_grid(grid):
    for r in range(GRID_SIZE):
        row = grid[r * GRID_SIZE:(r + 1) * GRID_SIZE]
        print(' '.join(str(v) if v != 0 else '.' for v in row))


def get_candidates(grid, idx):
    row, col = divmod(idx, GRID_SIZE)
    used = set()

    for c in range(GRID_SIZE):
        used.add(grid[row * GRID_SIZE + c])
    for r in range(GRID_SIZE):
        used.add(grid[r * GRID_SIZE + col])

    br, bc = BOX_SIZE * (row // BOX_SIZE), BOX_SIZE * (col // BOX_SIZE)
    for r in range(br, br + BOX_SIZE):
        for c in range(bc, bc + BOX_SIZE):
            used.add(grid[r * GRID_SIZE + c])

    return [v for v in range(1, 10) if v not in used]


def find_mrv_cell(grid):
    best_idx, best_candidates = -1, None
    for i in range(len(grid)):
        if grid[i] == 0:
            cands = get_candidates(grid, i)
            if best_candidates is None or len(cands) < len(best_candidates):
                best_idx, best_candidates = i, cands
                if len(cands) == 0:
                    break  # dead end found
    return best_idx, best_candidates


def heuristic(grid):
    return grid.count(0)



# A* search
def astar_solve(initial_grid, node_limit=2_000_000):
    start_time = time.perf_counter()

    counter = 0  # tie-breaker so heapq never compares grids directly
    g0 = GRID_SIZE * GRID_SIZE - initial_grid.count(0)
    h0 = heuristic(initial_grid)
    open_list = [(g0 + h0, counter, g0, initial_grid)]

    nodes_expanded = 0
    peak_open_size = 1

    while open_list:
        peak_open_size = max(peak_open_size, len(open_list))
        f, _, g, grid = heapq.heappop(open_list)
        nodes_expanded += 1

        idx, candidates = find_mrv_cell(grid)
        if idx == -1:
            elapsed = time.perf_counter() - start_time
            return grid, {
                "solved": True,
                "nodes_expanded": nodes_expanded,
                "peak_open_size": peak_open_size,
                "time_seconds": elapsed,
            }

        if not candidates:
            continue  # dead end, prune

        for v in candidates:
            new_grid = grid[:idx] + (v,) + grid[idx + 1:]
            g_new = g + 1
            h_new = heuristic(new_grid)
            counter += 1
            heapq.heappush(open_list, (g_new + h_new, counter, g_new, new_grid))

        if nodes_expanded >= node_limit:
            break

    elapsed = time.perf_counter() - start_time
    return None, {
        "solved": False,
        "nodes_expanded": nodes_expanded,
        "peak_open_size": peak_open_size,
        "time_seconds": elapsed,
    }



# Test data
TEST_PUZZLES = [
    "015000609369270040000600021024960050000000067796513000987042006040056008650009034",
    "008731954073000060095060137700000021960010040001500790006900500319000472500000080",
    "000502903072000016190000000047600105350004080000705042010350060005900700008276400",
    "005900006003006000000500000060008070050009623390002500040827300580130297000600004",
    "580607094400010060176000205700903000000000020008000003600100000041000806800000309",
    "000375120000082947210960085000430010006009258901200630000000092198007460524600000",
    "851302060400000038620000109046010000000209005005438610069003000712805300380906000",
    "000120830000003007300070620940500000800912306100060000071306000003250409029080703",
    "060009200980072600200065900420000100000006084009004000058003401000500800043600029",
    "870010604609000000001876059503701006907000000004000000000000093490100000006004500",
]


def parse_puzzle(s):
    return tuple(int(ch) for ch in s.replace('.', '0'))


def is_valid_solution(grid):
    def block_ok(vals):
        return sorted(vals) == list(range(1, 10))

    for r in range(GRID_SIZE):
        if not block_ok(grid[r * GRID_SIZE:(r + 1) * GRID_SIZE]):
            return False
    for c in range(GRID_SIZE):
        if not block_ok([grid[r * GRID_SIZE + c] for r in range(GRID_SIZE)]):
            return False
    for br in range(0, GRID_SIZE, BOX_SIZE):
        for bc in range(0, GRID_SIZE, BOX_SIZE):
            vals = [grid[(br + r) * GRID_SIZE + (bc + c)]
                    for r in range(BOX_SIZE) for c in range(BOX_SIZE)]
            if not block_ok(vals):
                return False
    return True


def main():
    for i, puzzle_str in enumerate(TEST_PUZZLES, start=1):
        grid = parse_puzzle(puzzle_str)
        print(f"=== Test case {i} ===")
        print("Start state:")
        print_grid(grid)

        solution, stats = astar_solve(grid)

        if solution and is_valid_solution(solution):
            print("\nGoal state (solved):")
            print_grid(solution)
            print("\nValid solution: Yes")
        else:
            print("\nNo valid solution found (or node limit reached).")

        print(f"Nodes expanded : {stats['nodes_expanded']}")
        print(f"Peak open list : {stats['peak_open_size']}")
        print(f"Time (seconds) : {stats['time_seconds']:.4f}")
        print()


if __name__ == "__main__":
    main()
