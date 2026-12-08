# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки
---
## A. Реализовать стек и очередь (src/lab10/structures.py)
В этой лабораторной мы реализуем базовые структуры данных **без использования классов** (кроме узла `Node`). Стек и очередь представлены как набор функций, работающих с встроенными типами Python: `list` и `collections.deque`.

### Импорты
```python
from collections import deque
```
- deque (двусторонняя очередь) используется для реализации очереди, так как она обеспечивает быстрое добавление и удаление с обоих концов за O(1).
---
## Стек (LIFO)
Стек работает по принципу Last In, First Out (последним пришел, первым ушел). В Python его удобно реализовывать на базе обычного списка list, где вершина стека — это последний элемент.

**`stack_push`**
```python 
def stack_push(st: list, item) -> None:
    """Добавить элемент на вершину стека."""
    st.append(item)
```
- Добавляет элемент в конец списка. Операция append в Python занимает амортизированное O(1).
---
**`stack_pop`**
```python
def stack_pop(st: list):
    """Снять верхний элемент и вернуть его."""
    if not st:
        raise IndexError("stack_pop: нельзя снять элемент с пустого стека")
    return st.pop()
```
- Снимает и возвращает последний элемент списка (вершину).

- Если стек пуст, выбрасывает понятное исключение IndexError, а не системную ошибку.
---
**`stack_peek`**
```python
def stack_peek(st: list):
    """Вернуть верхний элемент без удаления. Если пусто — None."""
    if not st:
        return None
    return st[-1]
```
- Возвращает последний элемент (индекс [-1]), не удаляя его. Если стек пуст, возвращает None.
---
**`stack_is_empty`**
```python
def stack_is_empty(st: list) -> bool:
    """Проверить, пуст ли стек."""
    return len(st) == 0
```
- Возвращает True, если длина списка равна нулю.

---
## Очередь (FIFO)

Очередь работает по принципу First In, First Out (первым пришел, первым ушел). Использование обычного list для неё неэффективно, так как удаление из начала pop(0) сдвигает все элементы (сложность O(n)). Поэтому мы используем deque.

**`queue_enqueue`**
```python 
def queue_enqueue(q: deque, item) -> None:
    """Добавить элемент в конец очереди."""
    q.append(item)
```
- Добавляет элемент в конец очереди (правый край). Сложность O(1).
---
**`queue_dequeue`**
```python
def queue_dequeue(q: deque):
    """Взять элемент из начала очереди."""
    if not q:
        raise IndexError("queue_dequeue: нельзя взять элемент из пустой очереди")
    return q.popleft()
```
- Извлекает и возвращает элемент из начала очереди (левый край) с помощью popleft(). Сложность O(1).

- Если очередь пуста, выбрасывает IndexError.
---
**`queue_peek`**
```python 
def queue_peek(q: deque):
    """Вернуть первый элемент без удаления. Если пусто — None."""
    if not q:
        return None
    return q[0]
```
- Возвращает первый элемент очереди (индекс [0]), не удаляя его.
---
**`queue_is_empty`**
```python
def queue_is_empty(q: deque) -> bool:
    """Проверить, пуста ли очередь."""
    return len(q) == 0
```
- Проверяет длину очереди.

---
### Задача на стек: is_balanced
```python
def is_balanced(s: str) -> bool:
    """
    Проверяет правильность скобочной последовательности (), [], {}.
    Остальные символы игнорируются. Возвращает True/False.
    """
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0
```
- Функция проходит по строке один раз.

- Если встречает открывающую скобку — кладет её в стек (stack_push).

- Если встречает закрывающую — проверяет, совпадает ли она с вершиной стека (используя словарь pairs). Если стек пуст или пара не совпадает — возвращает False.

- В конце проверяет, что стек пуст (все скобки закрылись).

---
## B. Реализовать односвязный список (src/lab10/linked_list.py)
Связный список — это структура, где каждый элемент (узел) хранит значение и ссылку на следующий элемент. В задании разрешено использовать класс только для узла Node.
**`class Node`**
```python
class Node:
    """Узел односвязного списка."""
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
```

- Единственный класс в этой работе. Содержит только конструктор.

- value — значение элемента, next — ссылка на следующий узел (по умолчанию None).
---
**`ll_from_list`**
```python
def ll_from_list(values: list) -> Node | None:
    """Собрать связный список из обычного list."""
    if not values:
        return None
    head = Node(values[0])
    current = head
    for val in values[1:]:
        current.next = Node(val)
        current = current.next
    return head
```
- Создает цепочку узлов из обычного списка. Если список пуст, возвращает None. Сложность O(n).
---
**`ll_to_list`**
```python 
def ll_to_list(head: Node | None) -> list:
    """Преобразовать связный список в обычный list."""
    result = []
    current = head
    while current:
        result.append(current.value)
        current = current.next
    return result
```
- Проходит по узлам от головы до конца и собирает их значения в обычный список.
---
**`ll_length`**
```python 
def ll_length(head: Node | None) -> int:
    """Вернуть количество узлов в списке."""
    count = 0
    current = head
    while current:
        count += 1
        current = current.next
    return count
```
- Считает количество узлов проходом по цепочке. Сложность O(n).

---
**`ll_prepend`**
```python 
def ll_prepend(head: Node | None, value) -> Node:
    """Добавить элемент в начало за O(1). Возвращает новую голову."""
    return Node(value, next=head)
```
- Создает новый узел и делает его ссылку на текущую голову. Возвращает новую голову. Операция занимает O(1).
---
**`ll_append`**
```python 
def ll_append(head: Node | None, value) -> Node:
    """Добавить элемент в конец (проход O(n)). Возвращает голову."""
    new_node = Node(value)
    if not head:
        return new_node
    current = head
    while current.next:
        current = current.next
    current.next = new_node
    return head
```
- Добавляет узел в конец списка. Чтобы найти конец, приходится идти от головы (сложность O(n)).

---
**`ll_insert`**
```python 
def ll_insert(head: Node | None, idx: int, value) -> Node:
    """Вставить элемент по индексу idx. Выбрасывает IndexError при выходе за границы."""
    if idx < 0:
        raise IndexError("ll_insert: отрицательный индекс")
    if idx == 0:
        return Node(value, next=head)
    current = head
    for _ in range(idx - 1):
        if not current:
            raise IndexError("ll_insert: индекс выходит за границы списка")
        current = current.next
    if not current:
        raise IndexError("ll_insert: индекс выходит за границы списка")
    current.next = Node(value, next=current.next)
    return head
```
- Вставляет элемент по индексу. Если индекс равен 0 — использует логику prepend. В остальных случаях ищет узел перед местом вставки.

- Включает проверки границ: если индекс отрицательный или больше длины списка, выбрасывает IndexError.
---
**`ll_remove`**
```python 
def ll_remove(head: Node | None, value) -> Node | None:
    """Удалить первое вхождение значения value. Возвращает новую голову."""
    if not head:
        raise ValueError(f"ll_remove: значение {value} не найдено")
    if head.value == value:
        return head.next
    current = head
    while current.next:
        if current.next.value == value:
            current.next = current.next.next
            return head
        current = current.next
    raise ValueError(f"ll_remove: значение {value} не найдено")
```
- Удаляет первое вхождение элемента. Если значение найдено в голове, возвращает новый head.next.

- Если элемента нет, выбрасывает ValueError (аналогично list.remove()).
---
**`ll_reverse`**
```python 
def ll_reverse(head: Node | None) -> Node | None:
    """Развернуть список на месте (итеративно, через 3 ссылки)."""
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev
```
- Разворачивает список на месте, не создавая новых узлов.

- Использует три указателя: prev (предыдущий), cur (текущий), nxt (следующий). Сложность O(n) по времени и O(1) по памяти.
---
**`ll_repr`**
```python 
def ll_repr(head: Node | None) -> str:
    """Строковое представление: [1] -> [2] -> [3] -> None"""
    if not head:
        return "None"
    parts = []
    current = head
    while current:
        parts.append(f"[{current.value}]")
        current = current.next
    return " -> ".join(parts) + " -> None"
```
- Возвращает красивое текстовое представление списка для вывода в консоль или отладки.

![фото](/images/lab10/2.png)
---

## C. Бенчмарки (src/lab10/bench.py)

Для проверки теории мы используем модуль timeit, чтобы замерить скорость операций на 10 000 и 100 000 элементов.
**`run_benchmarks`**
```python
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
```
- Очередь: сравнивается list.pop(0) (сдвиг всех элементов) и deque.popleft() (мгновенное удаление с края).

- Вставка в начало: сравнивается list.insert(0, x) (сдвиг массива) и ll_prepend (просто смена ссылки на голову).

- Результаты выводятся в консоль и сохраняются в data/lab10/bench.csv.



   
---
## Примеры запуска
### Проверка стека и очереди
- python -c "from src.lab10.structures import *; st=[]; stack_push(st, 'A'); stack_push(st, 'B'); print('Стек:', st); print('Сняли:', stack_pop(st)); q=deque(); queue_enqueue(q, 1); queue_enqueue(q, 2); print('Очередь:', q); print('Взяли:', queue_dequeue(q));"

![фото](/images/lab10/1.png)
---
### Проверка скобочной последовательности
- python -c "from src.lab10.structures import is_balanced; print('Правильные:', is_balanced('([{}])')); print('Неправильные:', is_balanced('([)]'));"

![фото](/images/lab10/2.png)
---
### Проверка разворота связного списка
- python -c "from src.lab10.linked_list import *; h = ll_from_list([10, 20, 30]); print('До реверса:', ll_repr(h)); h = ll_reverse(h); print('После реверса:', ll_repr(h));"

![фото](/images/lab10/3.png)
--- 
### Запуск бенчмарка

- python -m src.lab10.bench

![фото](/images/lab10/4.png)

![фото](/images/lab10/5.png)


