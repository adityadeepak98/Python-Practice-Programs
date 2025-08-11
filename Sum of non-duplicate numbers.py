def non_dup_nums(input_list):
    total_sum = 0
    for num in input_list:
        if input_list.count(num) == 1:
            total_sum += num
    return total_sum


input_list_given = non_dup_nums([1,2,2,3,4,4,4,5,6,7,7,7,8])
print(input_list_given)