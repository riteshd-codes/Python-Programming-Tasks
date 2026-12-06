def count_numbers(start, end=5):
    for number in range(start, end + 1):
        print(number, end=" ")
    print()
 
print("Using default end value:")
count_numbers(1)
 
print("Using given end value:")
count_numbers(3, 7)
