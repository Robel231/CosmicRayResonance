# Solution: Cosmic Ray Resonance

## Analysis

We need to compute:
$$ S = \bigoplus*{1 \le L \le R \le N} \left( \left( \sum*{k=L}^R A_k \right) + L + R \right) $$

Let $P_i$ be the prefix sum of $A$, i.e., $P_0 = 0, P_i = \sum_{k=1}^i A_k$.
Then $\sum_{k=L}^R A_k = P_R - P_{L-1}$.
The term becomes:
$$ T(L, R) = P*R - P*{L-1} + L + R $$
Rearranging terms to separate $L$ and $R$:
$$ T(L, R) = (P*R + R) - (P*{L-1} - L) $$
Let $X_i = P_i + i$ for $1 \le i \le N$.
Let $Y_i = P_i - (i+1)$ for $0 \le i \le N-1$.
Note: The term is $(P_R + R) - (P_{L-1} - L)$.
Let's align indices.
For a fixed $R$ and $L$, we take $X_R = P_R + R$ and we subtract a value depending on $L-1$.
Let $Z_k = P_k - (k+1)$.
Then $P_{L-1} - L = P_{L-1} - ((L-1) + 1) = Z_{L-1}$.
So $T(L, R) = X_R - Z_{L-1}$.
We need to compute $\bigoplus_{1 \le R \le N} \bigoplus_{0 \le j < R} (X_R - Z_j)$.

This is the XOR sum of pairwise differences between elements of array $X$ and a prefix of array $Z$.
Since we cannot simply compute all pairs (that would be $O(N^2)$), we compute the contribution of each bit position $b$ (from 0 to $\approx 60$) to the final answer.

## Bitwise Contribution

For the $b$-th bit, we want to count how many pairs $(R, j)$ with $0 \le j < R \le N$ satisfy that the $b$-th bit of $(X_R - Z_j)$ is 1. If this count is odd, the $b$-th bit of the answer is 1, otherwise 0.

The $b$-th bit of $(A - B)$ depends on the values of $A \pmod{2^{b+1}}$ and $B \pmod{2^{b+1}}$.
Let $a = X_R \pmod{2^{b+1}}$ and $z = Z_j \pmod{2^{b+1}}$.
The $b$-th bit of $(a - z)$ is 1 if and only if:

1. $a \ge z$ and $2^b \le a - z < 2^{b+1}$
   $\implies z \in (a - 2^{b+1}, a - 2^b]$
   Since $z \ge 0$, effectively $z \in [0, a - 2^b]$. (Wait, range check needs care).
   Actually: $a - z \in [2^b, 2^{b+1} - 1]$.
   $\implies z \le a - 2^b$ AND $z > a - 2^{b+1}$.
2. $a < z$ and borrowing happens.
   $(a - z) \pmod{2^{b+1}} \in [2^b, 2^{b+1} - 1]$.
   This corresponds to $a - z + 2^{b+1} \in [2^b, 2^{b+1} - 1]$.
   $\implies z \in (a, a + 2^b]$.

So for a fixed $X_R$ and bit $b$, we need to count how many $Z_j$ (with $j < R$) fall into specific ranges modulo $2^{b+1}$.

## Algorithm

Iterate $b$ from 0 to 60.
For each bit $b$:

1. Initialize a Fenwick Tree (or similar structure) to store counts of $Z_j \pmod{2^{b+1}}$.
   Since values can be up to $2^{b+1}$ (large), we use Coordinate Compression on the values of $Z \pmod{2^{b+1}}$ and the query boundaries derived from $X \pmod{2^{b+1}}$.
2. Iterate $R$ from 1 to $N$:
   a. Add $Z_{R-1} \pmod{2^{b+1}}$ to the Fenwick Tree.
   b. Calculate the target ranges for $Z_j$ based on $X_R \pmod{2^{b+1}}$.
   c. Query the Fenwick Tree for the count of $Z_j$'s in these ranges.
   d. Add count to total.
3. If total count is odd, add $2^b$ to result.

## Complexity

- Outer loop: 60 iterations.
- Inner loop: $N$ steps.
- Fenwick operations: $O(\log N)$.
- Coordinate compression: $O(N \log N)$.
  Total: $O(60 \cdot N \log N)$.
  With $N=50,000$, this is roughly $5 \cdot 10^7$ operations, which fits within 2 seconds.

## Implementation Details

- Use `bisect` for coordinate compression mapping in Python.
- Optimize the Fenwick Tree for speed.
