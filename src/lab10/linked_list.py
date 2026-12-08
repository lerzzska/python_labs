class Node:
    """Узел односвязного списка."""
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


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


def ll_to_list(head: Node | None) -> list:
    """Преобразовать связный список в обычный list."""
    result = []
    current = head
    while current:
        result.append(current.value)
        current = current.next
    return result


def ll_length(head: Node | None) -> int:
    """Вернуть количество узлов в списке."""
    count = 0
    current = head
    while current:
        count += 1
        current = current.next
    return count


def ll_prepend(head: Node | None, value) -> Node:
    """Добавить элемент в начало за O(1). Возвращает новую голову."""
    return Node(value, next=head)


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


def ll_insert(head: Node | None, idx: int, value) -> Node:
    """Вставить элемент по индексу idx. Выбрасывает IndexError при выходе за границы."""
    if idx < 0:
        raise IndexError("ll_insert: отрицательный индекс")
    
    if idx == 0:
        return Node(value, next=head)
        
    current = head
    # Идем до узла, который стоит ПЕРЕД местом вставки
    for _ in range(idx - 1):
        if not current:
            raise IndexError("ll_insert: индекс выходит за границы списка")
        current = current.next
        
    if not current:
        raise IndexError("ll_insert: индекс выходит за границы списка")
        
    current.next = Node(value, next=current.next)
    return head


def ll_remove(head: Node | None, value) -> Node | None:
    """Удалить первое вхождение значения value. Возвращает новую голову."""
    if not head:
        raise ValueError(f"ll_remove: значение {value} не найдено")
        
    if head.value == value:
        return head.next
        
    current = head
    while current.next:
        if current.next.value == value:
            current.next = current.next.next # "Выкидываем" узел из цепочки
            return head
        current = current.next
        
    raise ValueError(f"ll_remove: значение {value} не найдено")


def ll_reverse(head: Node | None) -> Node | None:
    """Развернуть список на месте (итеративно, через 3 ссылки)."""
    prev = None
    cur = head
    while cur:
        nxt = cur.next  # запоминаем следующий
        cur.next = prev # разворачиваем ссылку
        prev = cur      # сдвигаем prev
        cur = nxt       # сдвигаем cur
    return prev # prev теперь указывает на новую голову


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