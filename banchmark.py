import random
import time
import matplotlib.pyplot as plt


def run_insertion_sort(values):
    nums = list(values)
    for idx in range(1, len(nums)):
        current = nums[idx]
        pos = idx
        while pos > 0 and nums[pos - 1] > current:
            nums[pos] = nums[pos - 1]
            pos -= 1
        nums[pos] = current
    return nums


def _merge_two(left, right):
    merged = []
    i = j = 0
    left_len, right_len = len(left), len(right)

    while i < left_len and j < right_len:
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    if i < left_len:
        merged.extend(left[i:])
    if j < right_len:
        merged.extend(right[j:])
    return merged


def run_merge_sort(values):
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    left_half = run_merge_sort(values[:mid])
    right_half = run_merge_sort(values[mid:])
    return _merge_two(left_half, right_half)


def run_quick_sort(values):
    if len(values) <= 1:
        return list(values)

    pivot = random.choice(values)
    smaller, same, larger = [], [], []

    for item in values:
        if item < pivot:
            smaller.append(item)
        elif item > pivot:
            larger.append(item)
        else:
            same.append(item)

    return run_quick_sort(smaller) + same + run_quick_sort(larger)


def run_builtin_sort(values):
    return sorted(values)


def generate_dataset(pattern, size):
    items = list(range(size))
    if pattern == "reversed":
        return items[::-1]
    if pattern == "random":
        random.shuffle(items)
    return items


def benchmark_algo(sort_fn, sample, runs):
    fastest = None
    output = None

    for _ in range(runs):
        start = time.perf_counter()
        output = sort_fn(sample)
        elapsed = time.perf_counter() - start
        if fastest is None or elapsed < fastest:
            fastest = elapsed

    if output != sorted(sample):
        raise AssertionError(f"Incorrect sorting output from {sort_fn.__name__}")
    return fastest


def plot_results(timings, sizes, patterns, algo_names):
    fig, subplots = plt.subplots(1, len(patterns), figsize=(15, 5), sharey=True)

    for ax, pattern in zip(subplots, patterns):
        for name in algo_names:
            valid_points = [
                (sz, t) for sz, t in zip(sizes, timings[pattern][name]) if t is not None
            ]
            if not valid_points:
                continue
            x_vals, y_vals = zip(*valid_points)
            ax.plot(x_vals, y_vals, marker="s", linewidth=1.8, label=name)

        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(f"Input: {pattern}")
        ax.set_xlabel("Array size (n)")
        ax.grid(True, which="both", linestyle="--", alpha=0.35)

    subplots[0].set_ylabel("Execution time (s)")
    subplots[0].legend()
    fig.suptitle("Sorting Algorithms Performance Comparison")
    plt.tight_layout()
    plt.show()


def run_experiment():
    random.seed(42)

    algorithms = {
        "insertion": run_insertion_sort,
        "merge": run_merge_sort,
        "quick": run_quick_sort,
        "sorted()": run_builtin_sort,
    }
    input_sizes = [1000, 10000, 100000]
    data_patterns = ["sorted", "reversed", "random"]
    insertion_limit = 10000

    timings = {
        pattern: {name: [] for name in algorithms} for pattern in data_patterns
    }

    for pattern in data_patterns:
        for size in input_sizes:
            sample = generate_dataset(pattern, size)
            runs = 3 if size <= 10000 else 1

            for name, fn in algorithms.items():
                if name == "insertion" and size > insertion_limit:
                    timings[pattern][name].append(None)
                    continue

                elapsed = benchmark_algo(fn, sample, runs)
                timings[pattern][name].append(elapsed)
                print(f"[{pattern:8}] n={size:<6} | {name:9} -> {elapsed:.6f}s")

    plot_results(timings, input_sizes, data_patterns, list(algorithms.keys()))


if __name__ == "__main__":
    run_experiment()