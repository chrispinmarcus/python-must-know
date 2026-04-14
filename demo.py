# Using List comprehension
#value = [x +1 for x in range(10)]
#print(value)

#Get all the even numbers from 0 - 50
#evens = [number for number in range(50) if number % 2 == 0]
#print(evens)
options = ["any", "albany", "apple", "world", "hello", ""]
valid_strings = [
    string
    for string in options
    if len(string) >= 2 and string.startswith("a") and string.endswith("y")
]
print(valid_strings)
