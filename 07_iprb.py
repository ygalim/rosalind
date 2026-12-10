import sys

def recessives(n, populationsize):
    return n / populationsize * (n - 1) / (populationsize - 1)

def heteros(m, populationsize):
    return 0.25 * m / populationsize * (m - 1) / (populationsize - 1)

def recessivehetero(m, n, populationsize):
    return 0.5 * 2 * m / populationsize * n / (populationsize - 1)

with open(sys.argv[1]) as f:
    k, m, n = map(int, f.readline().split())

populationsize = k + m + n

probability = 1 - recessives(n, populationsize) - heteros(m, populationsize) - recessivehetero(m, n, populationsize)
print(f"{probability:.5f}")