from collections import deque


# СТЕК (LIFO) - на базе обычного list


def stack_push(st: list, item) -> None:
    """Добавить элемент на вершину стека."""
    st.append(item)


def stack_pop(st: list):
    """Снять верхний элемент и вернуть его."""
    if not st:
        raise IndexError("stack_pop: нельзя снять элемент с пустого стека")
    return st.pop()


def stack_peek(st: list):
    """Вернуть верхний элемент без удаления. Если пусто — None."""
    if not st:
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    """Проверить, пуст ли стек."""
    return len(st) == 0



# ОЧЕРЕДЬ (FIFO) - на базе collections.deque


def queue_enqueue(q: deque, item) -> None:
    """Добавить элемент в конец очереди."""
    q.append(item)


def queue_dequeue(q: deque):
    """Взять элемент из начала очереди."""
    if not q:
        raise IndexError("queue_dequeue: нельзя взять элемент из пустой очереди")
    return q.popleft()


def queue_peek(q: deque):
    """Вернуть первый элемент без удаления. Если пусто — None."""
    if not q:
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    """Проверить, пуста ли очередь."""
    return len(q) == 0



# ЗАДАЧА НА СТЕК: Проверка скобочной последовательности


def is_balanced(s: str) -> bool:
    """
    Проверяет правильность скобочной последовательности (), [], {}.
    Остальные символы игнорируются. Возвращает True/False.
    """
    stack = []
    # Словарь пар: закрывающая скобка -> открывающая
    pairs = {')': '(', ']': '[', '}': '{'}
    
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            # Если стек пуст или верхняя скобка не совпадает с парой
            if not stack or stack.pop() != pairs[char]:
                return False
                
    # В конце стек должен быть пуст (все скобки закрылись)
    return len(stack) == 0