def fibonacci_series(input_range):
    fibonacci_list = []
    a = 0
    b = 1
    for i in range(input_range):
        fibonacci_list.append(a)
        c = a + b
        a = b
        b = c
    return fibonacci_list


fibs_here = fibonacci_series(100)
print(fibs_here)

