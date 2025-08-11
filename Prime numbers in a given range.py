def prime_numbers(input_range):
    prime_numbers_list = []
    for i in range(0, input_range + 1):
        if i < 2:
            continue
        elif i == 2:
            prime_numbers_list.append(i)
        elif i > 2:
            for j in range(2, i):
                if i%j == 0:
                    break
            else:
                prime_numbers_list.append(i)

    return prime_numbers_list


primes = prime_numbers(100)
print(primes)


