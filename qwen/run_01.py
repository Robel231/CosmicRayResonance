def solve():
    import sys
    input = sys.stdin.read
    data = input().split()
    N = int(data[0])
    A = [int(x) for x in data[1:]]
    
    ans = 0
    for L in range(1, N + 1):
        for R in range(L, N + 1):
            current_sum = 0
            for k in range(L-1, R):
                current_sum += A[k]
            val = current_sum + L + R
            ans ^= val
            
    print(ans)

if __name__ == "__main__":
    solve()
