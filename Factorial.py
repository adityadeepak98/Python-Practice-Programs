def factorial_func(number):
    new_number = number
    i = 1
    while i < number:
        new_number *= i
        i += 1
    return new_number


output_number = factorial_func(4)
print(output_number)