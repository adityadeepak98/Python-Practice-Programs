def palindrome_func(input_string):
    new_string = input_string.lower()
    if new_string == new_string[::-1]:
        print("Yes, Palindrome!")
    else:
        print("No!")


palindrome_func("abracadabra")
palindrome_func("racecar")

