def prime_in_range(low, high):
    prime_numbers = []
    for i in range(low, high  + 1):
        if i < 2:
            continue
        elif i == 2:
            prime_numbers.append(i)
        else:
            for j in range(2, i):
                if i%j == 0:
                    break
            else:
                prime_numbers.append(i)
    return prime_numbers


primes_action = prime_in_range(0, 100)
print(primes_action)