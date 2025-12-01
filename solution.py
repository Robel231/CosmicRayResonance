import sys

# Increase recursion depth just in case
sys.setrecursionlimit(200000)

def solve():
    # Read all input at once
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    iterator = iter(input_data)
    try:
        N = int(next(iterator))
        A = [int(next(iterator)) for _ in range(N)]
    except StopIteration:
        return

    # Precompute P, X, Z
    P = [0] * (N + 1)
    curr = 0
    for i in range(N):
        curr += A[i]
        P[i+1] = curr
    
    # X_R = P_R + R for R in 1..N
    X = [P[r] + r for r in range(1, N + 1)]
    
    # Z_j = P_j - (j + 1) for j in 0..N-1
    Z = [P[j] - (j + 1) for j in range(N)]
    
    # We need to count pairs (j, r) such that 0 <= j < r <= N-1 (indices in X and Z arrays)
    # Note: X is 0-indexed here corresponding to R=1..N. X[k] corresponds to R=k+1.
    # Z is 0-indexed corresponding to j=0..N-1.
    # We need pairs where Z_index < X_index + 1?
    # Original: j < R.
    # X index k corresponds to R = k+1.
    # Z index m corresponds to j = m.
    # Condition: m < k + 1 => m <= k.
    # So we need pairs (Z[m], X[k]) with m <= k.
    
    # Wait, let's re-verify indices.
    # R goes from 1 to N.
    # j goes from 0 to R-1.
    # X array has length N. X[0] is for R=1.
    # Z array has length N. Z[0] is for j=0.
    # For X[k] (which is R=k+1), we need Z[m] with m < k+1, i.e., m <= k.
    # So we need pairs (Z[m], X[k]) with m <= k.
    
    # This is slightly different from standard inversion (m < k).
    # Here it includes m = k.
    # We can handle this by treating it as m < k + 1.
    # Or simply: Count pairs with m <= k.
    
    ans = 0
    
    # Max value estimation: N * 10^9 approx 5*10^13 < 2^46.
    # 50 bits should be enough.
    max_val = max(max(X), max(abs(z) for z in Z)) # Z can be negative?
    # P_j >= 0. j+1 >= 1. Z_j can be negative if P_j is small.
    # But A_i >= 1, so P_j >= j.
    # P_j - (j+1) >= j - j - 1 = -1.
    # Wait, if A_i = 1, P_j = j. Z_j = -1.
    # So Z can be negative.
    # Modulo arithmetic handles negatives correctly in Python (-1 % 8 = 7).
    # So it's fine.
    
    # Determine number of bits
    # Max absolute value is around 5e13. 2^46.
    # Let's check up to 50 bits.
    
    # We will use a recursive function that sorts by modulo and counts.
    # But doing it for each bit is slow if we re-sort every time.
    # Actually, sorting takes O(N log N). Doing it 50 times is 50 N log N.
    # 50 * 50000 * 16 approx 4e7 ops. This is fine.
    
    # To optimize:
    # We can pass the arrays.
    
    # Helper for counting
    # We need to count pairs (z, x) in (Z_subset, X_subset) such that
    # (x - z) % mod in [low, high]
    # This is equivalent to z % mod in [x - high, x - low] (modulo wrapped)
    
    import bisect
    
    def count_matches(z_arr, x_arr, bit):
        # z_arr and x_arr are sorted by val % (2**(bit+1))
        # We need to count pairs (z, x) such that bit 'bit' of (x-z) is 1.
        # Modulo M = 2**(bit+1).
        # Condition: (x - z) % M in [M/2, M-1].
        # Let T = M/2.
        # We need (x - z) % M >= T.
        # This occurs if:
        # 1. z <= x - T
        # 2. z > x (and wrap around implies z <= x - T + M ?)
        #    (x - z) % M = x - z + M.
        #    We need x - z + M >= T => z <= x + M - T = x + T.
        #    So if z > x, we need z <= x + T.
        # So valid z are in [0, x - T] U [x + 1, x + T].
        # (Assuming z, x in [0, M-1]).
        
        M = 1 << (bit + 1)
        T = 1 << bit
        cnt = 0
        n_z = len(z_arr)
        
        # We can iterate x and use bisect on z_arr
        # Or use sliding pointers since both are sorted.
        # Sliding pointers is O(N). Bisect is O(N log N).
        # Given N is small enough per chunk, bisect is easier to implement and fast in C.
        
        for x in x_arr:
            # Range 1: [0, x - T]
            # Range 2: [x + 1, x + T]
            
            # Count in [0, x - T]
            upper1 = x - T
            if upper1 >= 0:
                # bisect_right returns index where all elements < val are to the left?
                # No, <= val.
                # bisect_right(a, x): all e <= x are to left? No.
                # bisect_right(a, x) returns insertion point after x.
                # So a[:i] are <= x.
                c1 = bisect.bisect_right(z_arr, upper1)
                cnt += c1
            
            # Count in [x + 1, x + T]
            lower2 = x + 1
            upper2 = x + T
            
            # We need indices in [lower2, upper2]
            # i_left = bisect_left(z_arr, lower2)
            # i_right = bisect_right(z_arr, upper2)
            # count = i_right - i_left
            
            if lower2 < M: # Optimization check
                i_left = bisect.bisect_left(z_arr, lower2)
                # upper2 can be >= M, but z_arr elements are < M.
                # bisect_right will handle values larger than max(z_arr) correctly (returns len).
                i_right = bisect.bisect_right(z_arr, upper2)
                cnt += (i_right - i_left)
                
        return cnt

    # Recursive function
    def solve_recursive(indices_z, indices_x, bit):
        # indices_z: list of indices m where we consider Z[m]
        # indices_x: list of indices k where we consider X[k]
        # We want pairs with m <= k.
        # But this function is called after splitting by index.
        # So we assume all m in indices_z are <= all k in indices_x?
        # No, standard merge sort split:
        # Left block indices < Right block indices.
        # Pairs (Left, Right) satisfy index condition automatically.
        # Pairs (Left, Left) and (Right, Right) are handled recursively.
        # So we only need to count pairs between Left_Z and Right_X.
        
        if not indices_z or not indices_x:
            return 0
        
        # Base case?
        # Actually we can just pass the arrays of values directly if we don't need indices anymore.
        # But we need to split based on original indices.
        # So we need to pass the range [L, R) of indices we are considering.
        pass

    # Iterative Merge Sort approach to manage scope
    # We process each bit.
    # For a fixed bit, we run a merge-sort-like process on the indices 0..N-1.
    # At each merge step [L, R), mid = (L+R)/2.
    # We have Z indices in [L, mid) and X indices in [mid, R).
    # All Z indices < X indices, so the condition m <= k is satisfied.
    # We extract Z values for left part and X values for right part.
    # Modulo them, sort them, count matches.
    # Then we merge the sorted arrays? No, we don't need to merge sorted arrays for the next step 
    # because the next step (recursion up) would require re-sorting by modulo?
    # Actually, if we sort by modulo at bottom, can we use it up?
    # No, because modulo changes (2^b -> 2^{b+1}).
    # But wait, v % 2^{b+1} is related to v % 2^b?
    # Not easily for sorting.
    # So we just re-sort or re-extract at each level?
    # Re-extracting and sorting at each level of recursion tree:
    # Depth log N. At each level we process N elements.
    # Total N log N per bit.
    # Total 60 N log N.
    
    # Let's refine the loop.
    for b in range(50): # Up to 2^50
        total_matches = 0
        M = 1 << (b + 1)
        
        # We can implement the recursion iteratively or just use a function
        # We need to process ranges [0, N).
        # Stack for recursion: (L, R)
        stack = [(0, N)]
        
        while stack:
            L, R = stack.pop()
            if R - L <= 1:
                continue
            
            mid = (L + R) // 2
            stack.append((L, mid))
            stack.append((mid, R))
            
            # Process cross pairs: Z from [L, mid), X from [mid, R)
            # Extract and map
            # Optimization: Pre-calculate Z % M and X % M for the whole array?
            # Yes, do it once per bit.
            pass
        
        # Better:
        # Precompute mods for this bit
        z_mods = [z % M for z in Z]
        x_mods = [x % M for x in X]
        
        # Now run the merge sort structure
        # We can use a standard loop for merge sort (width 1, 2, 4...)
        width = 1
        while width < N:
            for i in range(0, N, width * 2):
                L = i
                mid = i + width
                R = min(i + width * 2, N)
                if mid >= R:
                    continue
                
                # Z from [L, mid), X from [mid, R)
                # We need to sort these subarrays to use bisect/two-pointers
                # Sorting small arrays is fast.
                # Python's Timsort is efficient.
                
                # Slice and sort
                # Note: We only need Z from left and X from right.
                zs = sorted(z_mods[L:mid])
                xs = sorted(x_mods[mid:R])
                
                # Count
                total_matches += count_matches(zs, xs, b)
                
            width *= 2
            
        if total_matches % 2 == 1:
            ans |= (1 << b)
            
    # Add diagonal contribution (L = R)
    # Term is (X_k - Z_k) for k in 0..N-1
    diag_xor = 0
    for k in range(N):
        val = X[k] - Z[k]
        diag_xor ^= val
        
    ans ^= diag_xor
            
    print(ans)

solve()
