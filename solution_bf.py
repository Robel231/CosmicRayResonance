import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    iterator = iter(input_data)
    try:
        N = int(next(iterator))
        A = [int(next(iterator)) for _ in range(N)]
    except StopIteration:
        return

    ans = 0
    for L in range(1, N + 1):
        current_sum = 0
        for R in range(L, N + 1):
            current_sum += A[R-1]
            val = current_sum + L + R
            ans ^= val
            
    print(ans)

if __name__ == "__main__":
    solve()
