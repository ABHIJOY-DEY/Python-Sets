# You are  Python
n = int(input())
N = set(map(int,input().split()))
m = int(input())
M = set(map(int,input().split()))
#print(N,M)
S = N & M
L = len(S)
print(*S)
print("Common Count:",L)