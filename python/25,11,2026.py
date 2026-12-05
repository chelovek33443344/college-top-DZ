#Задание 1
def print_quote():
    print('''"Don't compare yourself with anyone in this world...
if you do so, you are insulting yourself."

                                           Bill Gates''')

print_quote()

#задание 2
def print_even_numbers(a, b):
    for i in range(min(a, b) + 1, max(a, b)):
        if i % 2 == 0:
            print(i, end=' ')
    print()

print_even_numbers(1, 20)   

#Задание 4
def min_of_five(a, b, c, d, e):
    minimum = a
    for i in (b, c, d, e):
        if i < minimum:
            minimum = i
    return minimum

print(min_of_five(7, 3, 9, -2, 5))