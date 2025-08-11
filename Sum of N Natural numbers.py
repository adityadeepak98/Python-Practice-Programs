def natural_numbers(input_range):
    natural_numbers_list = []
    sum_num = 0
    for i in range(input_range+1):
        if i == 0:
            continue
        else:
            for j in range(i, i+1):
                sum_num += j
                natural_numbers_list.append(sum_num)

    return natural_numbers_list


natural_list = natural_numbers(10)
print(natural_list)