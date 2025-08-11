def separate_string(input_string):
    alphabets = []
    numbers = []
    for i in input_string:
        if i.isdigit():
            numbers.append(i)
        else:
            alphabets.append(i)
    return ", ".join(alphabets), ", ".join(numbers)


input_str = "aditya1234deepak7890"
names, numerals = separate_string(input_str)
print(names)
print(numerals)

