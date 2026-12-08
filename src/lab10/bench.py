import timeit
import csv
from collections import deque
from pathlib import Path

from src.lab10.linked_list import ll_prepend

def run_benchmarks():
    results = []
    n_sizes = [10_000, 100_000]

    for n in n_sizes:
        # 1. Сравнение очередей: list.pop(0) против deque.popleft()
        lst = list(range(n))
        dq = deque(range(n))
        
        t_list_pop = timeit.timeit(lambda: lst.pop(0), number=n)
        t_deque_pop = timeit.timeit(lambda: dq.popleft(), number=n)
        results.append(("list.pop(0) vs deque.popleft()", n, t_list_pop, t_deque_pop))

        # 2. Сравнение вставки в начало: list.insert(0) против ll_prepend
        lst2 = []
        t_list_insert = timeit.timeit(lambda: lst2.insert(0, 0), number=n)
        
        # Для ll_prepend используем контейнер, чтобы обновлять голову
        head_container = [None]
        def do_prepend():
            head_container[0] = ll_prepend(head_container[0], 0)
            
        t_ll_prepend = timeit.timeit(do_prepend, number=n)
        results.append(("list.insert(0) vs ll_prepend", n, t_list_insert, t_ll_prepend))

    # Вывод в консоль
    print(f"{'Операция':<35} | {'n':<7} | {'list':<10} | {'deque/LL':<10} | {'Ускорение':<10}")
    print("-" * 85)
    for op, n, t_list, t_other in results:
        speedup = t_list / t_other if t_other > 0 else float('inf')
        print(f"{op:<35} | {n:<7} | {t_list:.4f}s  | {t_other:.4f}s  | {speedup:.1f}x")

    # Сохранение в CSV
    path = Path("data/lab10/bench.csv")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["operation", "n", "list_time", "other_time", "speedup"])
        for op, n, t_list, t_other in results:
            writer.writerow([op, n, round(t_list, 5), round(t_other, 5), round(t_list/t_other, 2) if t_other else 0])

if __name__ == "__main__":
    run_benchmarks()