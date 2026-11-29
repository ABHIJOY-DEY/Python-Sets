n = int(input())
N = set(map(int,input().split()))
m = int(input())
M = set(map(int,input().split()))

D = N - M
if len(D) == 0:
    print("Is Subset: Yes")
else:
    print("Is Subset: No")