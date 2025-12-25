n = int(input("Enter a number to find its fibonacci series: "))
a=1
b=0
fibonacci_series = []
for i in range(n):
    fibonacci_series.append(b)
    a, b = b, a + b
print(fibonacci_series)
