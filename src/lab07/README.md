# ЛР7 — Поиск, сортировка и измерение времени
---
## A. Поиск (search.py)
---
### linear_search
```python 
def linear_search(nums: list, x: int) -> int:
    """Индекс первого вхождения x или -1.
    
    linear_search([4, 2, 7, 2], 2) -> 1
    linear_search([4, 2, 7, 2], 9) -> -1
    linear_search([], 1) -> -1
    """
    for i in range(len(nums)):
        if nums[i] == x:
            return i
    return -1
```
- Функция linear_search выполняет последовательный перебор элементов списка nums, сравнивая каждый из них с искомым значением x, чтобы найти индекс первого вхождения. Она возвращает индекс найденного элемента или -1, если элемента в списке нет, а её временная сложность в худшем случае составляет 
O(n).
---
### binary_search
```python
def binary_search(sorted_nums: list, x: int) -> int:
    """Индекс x в отсортированном по возрастанию списке или -1.
    На неотсортированном списке результат не определён.
    
    binary_search([1, 3, 5, 7], 5) -> 2
    binary_search([1, 3, 5, 7], 4) -> -1
    binary_search([5], 5) -> 0
    binary_search([], 5) -> -1
    """
    lo = 0
    hi = len(sorted_nums) - 1
    
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_nums[mid] == x:
            return mid
        elif sorted_nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```
- Функция binary_search реализует алгоритм бинарного поиска для нахождения индекса элемента x в отсортированном списке, последовательно сужая область поиска в два раза (сравнивая искомое значение с центральным элементом mid). Благодаря логарифмической сложности, она работает крайне быстро даже на огромных массивах, возвращая индекс найденного элемента или -1, если элемента в списке нет.
---
### two_sum_brute
```python
def two_sum_brute(nums: list, target: int) -> tuple[int, int] | None:
    """Пара индексов (i, j), i < j, nums[i] + nums[j] == target, или None.
    
    two_sum_brute([2, 7, 11, 15], 9) -> (0, 1)
    two_sum_brute([1, 2], 10) -> None
    """
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None
```
- Функция two_sum_brute реализует наивный алгоритм поиска двух индексов (i, j), элементы под которыми в сумме дают заданное значение target, путем перебора всех возможных пар с помощью двух вложенных циклов. При нахождении подходящей пары она возвращает кортеж с индексами, а если такой пары нет — возвращает None.
---
### two_sum_fast
```python
def two_sum_fast(nums: list, target: int) -> tuple[int, int] | None:
    """То же, что two_sum_brute, но за один проход со словарём."""
    seen = {}
    for i in range(len(nums)):
        complement = target - nums[i]
        if complement in seen:
            return (seen[complement], i)
        seen[nums[i]] = i
    return None
```
- Функция two_sum_fast решает задачу поиска двух индексов с заданной суммой за один проход, используя словарь seen для запоминания уже просмотренных чисел и их позиций. На каждом шаге она вычисляет complement (разницу между target и текущим элементом) и проверяет его наличие в словаре, что позволяет снизить временную сложность.
---
## B. Сортировки (sorting.py)
---
### bubble_sort
```python
def bubble_sort(nums: list) -> list:
    """Новый список, отсортированный по возрастанию. Исходный не меняется."""
    # Создаем копию, чтобы не менять исходный список 
    arr = list(nums)
    n = len(arr)
    
    for i in range(n):
        swapped = False
        # Последние i элементов уже на своих местах
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # Оптимизация - если обменов не было, список уже отсортирован
        if not swapped:
            break
    return arr
```
- Функция bubble_sort создает копию исходного списка и возвращает его отсортированную версию, не изменяя входные данные. Алгоритм сравнивает соседние элементы и меняет их местами, если они стоят неправильно, а флаг swapped позволяет досрочно завершить работу, если список уже отсортирован.
---
### insertion_sort
```python 
def insertion_sort(nums: list) -> list:
    """Тот же контракт, что у bubble_sort."""
    arr = list(nums)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Сдвигаем элементы больше key на одну позицию вправо
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
```
- Функция insertion_sort создаёт копию списка и по одному элементу вставляет их на нужное место, сдвигая более крупные числа вправо (прямо как когда вы раскладываете игральные карты в руке по порядку). Исходный массив не меняется, а благодаря такому подходу алгоритм работает очень быстро на почти отсортированных данных, хотя в худшем случае всё равно требует времени.
---
### selection_sort
```python 
def selection_sort(nums: list) -> list:
    """Тот же контракт, что у bubble_sort."""
    arr = list(nums)
    n = len(arr)
    for i in range(n):
        # Ищем минимальный элемент в оставшейся части
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        # Меняем местами текущий и найденный минимальный
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
```
- Функция selection_sort создаёт копию списка и сортирует его, каждый раз находя самый маленький элемент в оставшейся части и меняя его местами с текущим (как если бы вы каждый раз выбирали самое маленькое яблоко из кучи). Исходный массив при этом не меняется, но из-за того, что для поиска каждого минимума приходится перебирать все оставшиеся элементы, алгоритм всегда работает медленно.
---
## C. Проверка против эталона (check.py)
---
### check_sorting

```python
def check_sorting(fn, trials=100):
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        original = list(nums)
        result = fn(nums)
        # Проверка, что отсортировали правильно
        assert result == sorted(nums), f"{fn.__name__} ошиблась на {nums}: получилось {result}"
        # Проверка, что исходный список не изменился
        assert nums == original, f"{fn.__name__} изменила исходный список!"
```
- Функция check_sorting проверяет правильность работы вашей сортировки, прогоняя её на 100 случайных списках и сравнивая результат со встроенной в Python функцией sorted(). Она также гарантирует, что исходный список остался неизменным, и если находит хоть одну ошибку, то сразу останавливает программу и показывает, на каком именно списке произошел сбой.
---
### check_search
```python
def check_search():
    for _ in range(50):
        nums = [random.randint(-20, 20) for _ in range(random.randint(0, 30))]
        x = random.randint(-20, 20)
        # Тест линейного поиска
        try:
            expected_linear = nums.index(x)
        except ValueError:
            expected_linear = -1  
        res_linear = linear_search(nums, x)
        assert res_linear == expected_linear, f"linear_search ошибся на {nums} для {x}: {res_linear} != {expected_linear}"
        # Тест бинарного поиска
        sorted_nums = sorted(nums)
        res_bin = binary_search(sorted_nums, x)
        # Проверяем, есть ли x в исходном списке
        if x not in nums:
            assert res_bin == -1, f"binary_search должен был вернуть -1 для {x} на {sorted_nums}, но вернул {res_bin}"
        else:
            assert res_bin != -1, f"binary_search не нашел {x} на {sorted_nums}"
            # Главная проверка: по индексу res_bin в отсортированном списке должен лежать x
            assert sorted_nums[res_bin] == x, f"binary_search вернул неверный индекс {res_bin} (там {sorted_nums[res_bin]}) для {x} на {sorted_nums}"
```
- Функция check_search 50 раз генерирует случайные списки и проверяет, насколько правильно ваши самописные функции linear_search и binary_search справляются с поиском элементов по сравнению со встроенными возможностями Python. Она гарантирует, что поиск возвращает -1, если элемента нет в списке, а если элемент есть — проверяет, что бинарный поиск вернул именно тот индекс, где действительно лежит нужное число.
---
### check_two_sum
```python
def check_two_sum(trials=100):
    for _ in range(trials):
        n = random.randint(2, 20)
        nums = [random.randint(-50, 50) for _ in range(n)]
        # Генерируем target, который точно есть в списке
        if n >= 2:
            i, j = random.sample(range(n), 2)
            target = nums[i] + nums[j]
        else:
            target = random.randint(-100, 100)
            
        res_brute = two_sum_brute(nums, target)
        res_fast = two_sum_fast(nums, target)
        # Оба должны найти пару или оба вернуть None
        assert (res_brute is None and res_fast is None) or (res_brute is not None and res_fast is not None), \
            f"Расхождение на {nums} с target={target}. Brute: {res_brute}, Fast: {res_fast}"
        # Если нашли, проверяем сумму
        if res_brute:
            i, j = res_brute
            assert nums[i] + nums[j] == target, f"Brute вернул неверные индексы: {res_brute}"
            i, j = res_fast
            assert nums[i] + nums[j] == target, f"Fast вернул неверные индексы: {res_fast}"
```
- Функция check_two_sum проверяет оба ваших алгоритма поиска пары (медленный brute и быстрый fast) на 100 случайных списках, чтобы убедиться, что они работают одинаково и без ошибок. Она специально генерирует такую сумму (target), которая точно есть в списке, и гарантирует, что оба алгоритма либо найдут правильные индексы (дающие в сумме target), либо оба вернут None, если пары нет.

### python -m src.lab07.check

![фото](/images/lab07/1.png) 
---
## D. Бенчмарк (bench.py)
### в bench.csv
---
![фото](/images/lab07/bench.png) 
---
### python -m src.lab07.bench
![фото](/images/lab07/terminal.png) 
---
Модуль генерирует случайные данные (random.seed(42) для воспроизводимости) и замеряет время выполнения с помощью timeit. Для квадратичных сортировок на n=100000 добавлено ограничение: если алгоритм работает слишком долго, в таблицу пишется >60, чтобы скрипт не зависал на несколько часов. Результаты выводятся в консоль и сохраняются в data/lab07/bench.csv через функцию write_csv из ЛР4.

