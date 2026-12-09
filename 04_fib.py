import sys
with open(sys.argv[1]) as f:
    n, k = map(int, f.readline().split())

def population(n):
    if n == 1:
        return 1
    if n==2:
        return 1
    return population(n - 1) + population(n - 2) * k
print(population(n))