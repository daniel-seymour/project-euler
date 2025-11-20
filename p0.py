# the square of an odd number is odd. 
# the square of an even number is even.
cumalative_sum = 0

for i in range(1,388000):
    if i % 2 != 0:
        cumalative_sum += i*i
print(cumalative_sum)