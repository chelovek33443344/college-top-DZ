#задание 1
def print_quote():
    print('''"Don't let the noise of others' opinions
drown out your own inner voice."

                                Steve Jobs''')
print_quote()    
#задание 2
def print_odd_numbers(a, b):
    for n in range(min(a, b) + 1, max(a, b)):
        if n % 2 != 0:
            print(n, end=' ')
    print()

print_odd_numbers(4, 15)
#задание 4
def max_of_four(a, b, c, d):
    return max(a, b, c, d)

print(max_of_four(3, 8, 5, 2))
#задание 5
def sum_range(start, end):
    return sum(range(start, end + 1))

print(sum_range(1, 10))