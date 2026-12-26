import heapq

GRID_DIM = 3
TARGET_BOARD = (1, 2, 3, 4, 5, 6, 7, 8, 0)

TARGET_POS = {
    tile: (idx // GRID_DIM, idx % GRID_DIM)
    for idx, tile in enumerate(TARGET_BOARD)
}

DIRECTIONS = (
    (-1, 0, "Up"),
    (1, 0, "Down"),
    (0, -1, "Left"),
    (0, 1, "Right"),
)


def heuristic_distance(board):
    dist = 0
    for idx, val in enumerate(board):
        if val == 0:
            continue
        cur_row, cur_col = divmod(idx, GRID_DIM)
        goal_row, goal_col = TARGET_POS[val]
        dist += abs(cur_row - goal_row) + abs(cur_col - goal_col)
    return dist


def get_next_states(board):
    empty_idx = board.index(0)
    row, col = divmod(empty_idx, GRID_DIM)
    results = []

    for dr, dc, label in DIRECTIONS:
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < GRID_DIM and 0 <= new_col < GRID_DIM:
            swap_idx = new_row * GRID_DIM + new_col
            updated = list(board)
            updated[empty_idx], updated[swap_idx] = updated[swap_idx], updated[empty_idx]
            results.append((tuple(updated), label))

    return results


def is_solvable(board):
    numbers = [num for num in board if num != 0]
    inv_count = 0
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inv_count += 1
    return inv_count % 2 == 0


def solve_puzzle(initial_board):
    if not is_solvable(initial_board):
        return None

    open_heap = [(heuristic_distance(initial_board), 0, initial_board)]
    cost_so_far = {initial_board: 0}
    came_from = {initial_board: None}

    while open_heap:
        _, g_score, current = heapq.heappop(open_heap)

        if current == TARGET_BOARD:
            steps = []
            node = current
            while came_from[node] is not None:
                prev_board, action = came_from[node]
                steps.append((action, node))
                node = prev_board
            steps.reverse()
            return steps

        if g_score > cost_so_far.get(current, float("inf")):
            continue

        for next_board, action in get_next_states(current):
            tentative_g = g_score + 1
            if next_board not in cost_so_far or tentative_g < cost_so_far[next_board]:
                cost_so_far[next_board] = tentative_g
                came_from[next_board] = (current, action)
                priority = tentative_g + heuristic_distance(next_board)
                heapq.heappush(open_heap, (priority, tentative_g, next_board))

    return None


def print_board(board):
    for row_start in range(0, GRID_DIM * GRID_DIM, GRID_DIM):
        line = [str(x) if x != 0 else "." for x in board[row_start:row_start + GRID_DIM]]
        print(" ".join(line))
    print("-" * 5)


def main():
    raw = input("اكتب الـ 9 أرقام مفصولين بمسافة (0 للفراغ): ").split()
    try:
        start_board = tuple(int(x) for x in raw)
    except ValueError:
        start_board = ()

    if len(start_board) != 9 or set(start_board) != set(range(9)):
        print("الإدخال لازم يكون الأرقام من 0 إلى 8 بدون تكرار")
        return

    path = solve_puzzle(start_board)
    if path is None:
        print("الحالة دي غير قابلة للحل")
        return

    print("\nالبداية:")
    print_board(start_board)
    for step_num, (action, board) in enumerate(path, start=1):
        print(f"خطوة {step_num}: {action}")
        print_board(board)
    print(f"إجمالي عدد الحركات: {len(path)}")


if __name__ == "__main__":
    main()