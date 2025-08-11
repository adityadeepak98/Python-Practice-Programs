def fibonacci_series(low, high):
    fibonacci_list = []
    a = 0
    b = 1
    for i in range(low, high + 1):
        fibonacci_list.append(a)
        c = a + b
        a = b
        b = c
        if a >= high:
            break
    return fibonacci_list


fibs_here = fibonacci_series(0, 100)
print(fibs_here)

