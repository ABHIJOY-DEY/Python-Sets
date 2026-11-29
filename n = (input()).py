n = int(input())
N = set(map(int,input().split()))
m = int(input())
M = set(map(int,input().split()))

D = N - M
L = len(D)
print(*sorted(D))
print("Difference Count:",L)