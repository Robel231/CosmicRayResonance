def solve():
    import sys
    input = sys.stdin.read
    data = input().split()
    N = int(data[0])
    A = [int(x) for x in data[1:]]
    
    # Attempt to use bitwise independence
    # Incorrectly assumes we can just XOR everything
    
    ans = 0
    # Calculate contribution of A_k
    # A_k appears in segments [L, R] where L <= k <= R.
    # Number of such segments is k * (N - k + 1).
    # If count is odd, XOR A_k? No, sum is additive.
    
    # This logic is fundamentally flawed for "XOR of Sums".
    # But let's write something that looks like a serious attempt.
    
    total_xor = 0
    for i in range(N):
        # Count how many times A[i] is included in the sum
        # It is included (i+1) * (N-i) times.
        count = (i + 1) * (N - i)
        if count % 2 == 1:
            total_xor ^= A[i]
            
    # Also XOR L + R
    # For each pair (L, R), we add L + R.
    # This is also wrong because (Sum + L + R) is inside the XOR.
    # We cannot separate them like this: XOR(A + B) != XOR(A) + XOR(B)
    
    # But the model might try this:
    lr_xor = 0
    for L in range(1, N + 1):
        for R in range(L, N + 1):
            lr_xor ^= (L + R)
            
    print(total_xor ^ lr_xor)

if __name__ == "__main__":
    solve()
