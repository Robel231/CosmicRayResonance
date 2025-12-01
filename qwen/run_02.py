def solve():
    import sys
    input = sys.stdin.read
    data = input().split()
    N = int(data[0])
    A = [int(x) for x in data[1:]]
    
    P = [0] * (N + 1)
    for i in range(N):
        P[i+1] = P[i] + A[i]
        
    ans = 0
    for L in range(1, N + 1):
        for R in range(L, N + 1):
            val = (P[R] - P[L-1]) + L + R
            ans ^= val
            
    print(ans)

if __name__ == "__main__":
    solve()
