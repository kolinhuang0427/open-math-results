# Proof: Failure of Linear Speedup for Binary Two-Way-Input Two-Worktape Turing Machines

We settle **Open Problem 1** of Amir M. Ben-Amram, Niels H. Christensen, and Jakob Grue Simonsen, *"Computational Models with No Linear Speedup"*, *Chicago Journal of Theoretical Computer Science* **2012**, Article 7, pp. 1–24 (`doi:10.4086/cjtcs.2012.007`), in the affirmative, establishing an exact matching $(1 \pm \varepsilon)\frac{6}{5}n$ time threshold for binary-alphabet deterministic Turing machines with a **two-way** read-only input tape and two semi-infinite read-write work tapes (`2-2T1-DM`s).

---

## 1. Machine Model and Language Family

In accordance with Section 2 (p. 6) of Ben-Amram, Christensen, and Simonsen (2012) and Papadimitriou's standard multi-tape model cited therein (`[27]`):

- A **`2-2T1-DM`** is a deterministic Turing machine with input alphabet $\{0, 1\}$, work-tape alphabet $\{0, 1\}$ (where `0` doubles as the blank symbol), one **two-way** read-only input tape, and two semi-infinite two-way read-write work tapes (Tape 2 and Tape 3).
- Each tape has a single head. The input tape carries a left end marker $\vdash$ at cell $0$ and a right end marker $\dashv$ at cell $n+1$ (for an input $x \in \{0,1\}^n$ placed on cells $1, \dots, n$). Each work tape carries a left end marker $\vdash$ at cell $0$ and blank-initialized (`0`) cells $1, 2, 3, \dots$.
- Initially, all three heads scan cell $0$ ($\vdash$) in the start state $q_0$.
- In each transition, depending on the current state $q \in Q_M$ and the three scanned symbols, the machine enters a new state $q' \in Q_M$, writes a symbol in $\{0, 1\}$ onto each non-marker work-tape cell currently scanned (leaving $\vdash$ unchanged), and moves each head by $d_s \in \{-1, 0, +1\}$ (left `L`, stay-put `S`, or right `R`), without stepping past $\vdash$ or $\dashv$.
- The machine halts in a designated accept or reject state. Its running time on input $x$ is the total number of transitions executed until halting.

*(As noted in Section 6, the lower bound holds identically even for doubly-infinite work tapes and arbitrary finite state sets $Q_M$.)*

For an integer $k \ge 5$ and a binary string $w \in \{0, 1\}^m$, let $r_{\mathrm{pad}} = (-m) \bmod k \in \{0, \dots, k-1\}$, let $Q = \lceil m / k \rceil = (m + r_{\mathrm{pad}}) / k$, and let $c_k(w) \in \{0, 1\}^{(k+1)Q}$ be obtained by appending $r_{\mathrm{pad}}$ zero bits to $w$, splitting the resulting string into $Q$ blocks of length $k$, and prepending a `1` separator bit before each block. (This matches Definition 2.3 of Ben-Amram, Christensen, and Simonsen 2012.)

For each odd integer $k \ge 5$, define the binary language
$$L'_k \;=\; \bigl\{\, 1^p 0 \, c_k(w) \, 0 \, i \;\big|\; p \ge 1,\; w \in \{0,1\}^{2^p},\; i \in \{0,1\}^p,\; w_{\mathrm{val}(i)} = 1 \,\bigr\},$$
where $\mathrm{val}(i) = \sum_{j=0}^{p-1} i_j 2^j \in \{0, \dots, 2^p - 1\}$ interprets $i = i_0 \dots i_{p-1}$ in binary least significant bit first, and $w = w_0 \dots w_{2^p - 1}$.

For any valid string of parameter $p$, its length is
$$n(p, k) \;=\; (p + 1) + (k + 1)\lceil 2^p / k \rceil + 1 + p \;=\; (k + 1)\lceil 2^p / k \rceil + 2p + 2.$$
In particular, with $m = 2^p$, we have
$$m \;\le\; |c_k(w)| \;\le\; \left(1 + \frac{1}{k}\right)m + k + 1 \qquad\text{and}\qquad |c_k(w)| + 2p + 2 \;=\; n(p, k).$$

---

## 2. Main Theorem

**Theorem 1.** *For every $\varepsilon > 0$, there exists an odd integer $k \ge 5$ (specifically, any odd $k \ge \max(5, \lceil 16 / \varepsilon \rceil)$) such that:*
1. *(Upper bound) There is a `2-2T1-DM` $M_{k,\varepsilon}$ over $\{0, 1\}$ that decides $L'_k$ and halts in at most $(1 + \varepsilon)\cdot \frac{6}{5} n$ transitions on every input $x \in \{0, 1\}^n$ with $n \ge 10$ (and at most $n + 2$ transitions on $n \le 9$).*
2. *(Lower bound) Every `2-2T1-DM` $M$ over $\{0, 1\}$ that decides $L'_k$ takes at least $(1 - \varepsilon)\cdot \frac{6}{5} n$ transitions on at least one input of length $n(p, k)$ for every sufficiently large $p$ (hence on infinitely many inputs).*

**Corollary (Failure of Linear Speedup for `2-2T1-DM`s).** *The linear speedup theorem does not hold for `2-2T1-DM`s with fixed alphabet $\{0, 1\}$. Specifically, taking $\varepsilon = 1/10$ and any odd $k \ge 160$, $L'_k$ is decided in worst-case time at most $1.32n$ (for all $n \ge 10$, and at most $n + 2$ for $n \le 9$), while no `2-2T1-DM` over $\{0, 1\}$ decides $L'_k$ in time at most $1.08n$ for all sufficiently large $n$. More generally, for any constant $\alpha \in (0, 1)$, choosing $\varepsilon = (1 - \alpha)/(1 + \alpha)$ yields a binary language $L'_k$ decidable in time at most $(1 + \varepsilon)\frac{6}{5}n$ (for all $n \ge 10$) that cannot be sped up to time $\alpha \cdot (1 + \varepsilon)\frac{6}{5}n = (1 - \varepsilon)\frac{6}{5}n$.*

---

## 3. Auxiliary Number-Theoretic Lemmas

**Lemma 1 (Streaming Division by $5k$).** *Let $k \ge 5$ be odd and $p \ge 1$. Consider the finite-state transducer with state $\mathrm{rem} \in \{0, \dots, 5k - 1\}$ initialized to $\mathrm{rem}_0 = 1$ that, on step $j = 1, \dots, p$, outputs $b_j = \lfloor 2\mathrm{rem}_{j-1} / (5k) \rfloor \in \{0, 1\}$ and updates $\mathrm{rem}_j = 2\mathrm{rem}_{j-1} - 5k b_j$. Then:*
1. *$b_1 \dots b_p$ is the $p$-bit MSB-first binary representation (possibly with leading zeros) of $q_1 = \lfloor 2^p / (5k) \rfloor$, and $\mathrm{rem}_p = 2^p \bmod (5k)$.*
2. *Because $5k$ is odd, $1 \le \mathrm{rem}_p \le 5k - 1$.*
3. *Setting $r_0 = \lceil \mathrm{rem}_p / k \rceil \in \{1, 2, 3, 4, 5\}$ and $r_{\mathrm{pad}} = (k - (\mathrm{rem}_p \bmod k)) \bmod k \in \{0, \dots, k-1\}$, we have $Q = \lceil 2^p / k \rceil = 5q_1 + r_0$ and $r_{\mathrm{pad}} = (-2^p) \bmod k$.*

*Proof.* By induction on $j$: for $j = 0$, $2^0 = 0 \cdot 5k + 1$. Assuming $2^{j-1} = q^{(j-1)} \cdot 5k + \mathrm{rem}_{j-1}$ with $0 \le \mathrm{rem}_{j-1} < 5k$, we have $2^j = (2q^{(j-1)} + b_j)\cdot 5k + \mathrm{rem}_j$ with $0 \le \mathrm{rem}_j < 5k$, since $0 \le 2\mathrm{rem}_{j-1} < 10k$. Hence $q^{(p)} = \sum_{j=1}^p b_j 2^{p-j} = \lfloor 2^p/(5k)\rfloor < 2^p$ and $\mathrm{rem}_p = 2^p \bmod (5k)$. Since $5k$ is odd and $5k > 1$, $5k \nmid 2^p$, so $1 \le \mathrm{rem}_p \le 5k - 1$. Dividing $2^p = 5k q_1 + \mathrm{rem}_p$ by $k$ yields $Q = \lceil 2^p / k \rceil = 5q_1 + \lceil \mathrm{rem}_p / k \rceil = 5q_1 + r_0$ with $r_0 \in \{1, \dots, 5\}$, and $2^p \equiv \mathrm{rem}_p \pmod k$, giving $r_{\mathrm{pad}} = (-2^p) \bmod k$. $\square$

**Lemma 2 (Borrow-Depth and Amortized Decrement Bound).** *Let $k \ge 5$ be odd, $p \ge 1$, and $q_1 = \lfloor 2^p / (5k) \rfloor$. Suppose $q_1$ is stored in $p$ binary cells (MSB at cell $1$, LSB at cell $p$) and decremented $M$ times with $1 \le M < q_1$, where each decrement scans left from cell $p$ flipping `0` to `1` until encountering `1`, flips that `1` to `0`, and returns right to cell $p$. Set $j_{\max} = \lceil \log_2(5k(M+1)) \rceil$. Then:*
1. *No decrement ever inspects a cell to the left of position $p - j_{\max} + 1$ (equivalently, no borrow crosses bit index $j_{\max} - 1$, counting the LSB as index $0$).*
2. *The total number of head/cell transitions across all $M$ decrements is at most $6M + j_{\max}^2$.*

*Proof.* (1) Write $r = 2^p \bmod (5k) \in \{1, \dots, 5k - 1\}$ (by Lemma 1(2)). If $j_{\max} > p$, the bound holds vacuously since the number has only $p$ bits. Otherwise $j := j_{\max} \le p$, and by definition $2^j \ge 5k(M+1)$. Write $q_1 = u \cdot 2^j + v$ with $0 \le v < 2^j$. Then
$$5k v + r \;=\; 2^p - 5k u \cdot 2^j \;\equiv\; 0 \pmod{2^j}$$
because $j \le p$ implies $2^j \mid 2^p$. Since $5k v + r \ge r \ge 1$, we must have $5k v + r \ge 2^j \ge 5k(M+1)$. Because $r < 5k$, this yields $5k v > 5k M$, hence $v > M$. Therefore the lower $j$ bits of $q_1$ encode an integer strictly greater than $M$, so subtracting $1$ exactly $M$ times never borrows out of bit index $j - 1$.

(2) A decrement stopping at bit index $t \in \{0, \dots, j_{\max} - 1\}$ flips $t$ trailing `0`s to `1` while moving left ($t$ transitions), flips bit $t$ from `1` to `0` while staying put ($1$ transition), and returns right $t$ cells to the LSB ($t$ transitions), taking $2t + 1$ transitions in total. Between any two decrements that flip bit $t$ from `1` to `0`, the counter decreases by $2^{t+1}$, so bit $t$ stops at most $\lceil M / 2^{t+1} \rceil \le \lfloor M / 2^t \rfloor + 1$ (in fact $\lceil M / 2^t \rceil \le M/2^t + 1$) times. Summing over $t = 0, \dots, j_{\max} - 1$ gives
$$\sum_{t=0}^{j_{\max}-1} (2t + 1)\left(\frac{M}{2^t} + 1\right) \;\le\; M \sum_{t=0}^{\infty} \frac{2t + 1}{2^t} + \sum_{t=0}^{j_{\max}-1} (2t + 1) \;=\; 6M + j_{\max}^2,$$
using $\sum_{t=0}^\infty t/2^t = 2$, $\sum_{t=0}^\infty 1/2^t = 2$, and $\sum_{t=0}^{j_{\max}-1}(2t+1) = j_{\max}^2$. *(In fact, using $\lceil M / 2^{t+1} \rceil \le M / 2^{t+1} + 1$ sharpens the linear term to $3M$, so $6M + j_{\max}^2$ holds with a factor-of-$2$ cushion.)* $\square$

---

## 4. Upper Bound Proof

Fix $\varepsilon > 0$ and any odd integer $k \ge \max(5, \lceil 16 / \varepsilon \rceil)$. Notice that $45 / \varepsilon < 6k$, i.e., $\frac{6}{5} + \frac{9}{k} < (1 + \varepsilon)\frac{6}{5}$, and also $\frac{6}{k+1} < \frac{3}{8}\varepsilon < \frac{6}{5}\varepsilon$, so $1 + \frac{6}{k+1} < (1 + \varepsilon)\frac{6}{5}$. We choose a finite threshold $p_0 = p_0(k, \varepsilon) \ge 4$ large enough that:
- $q_1 = \lfloor 2^p / (5k) \rfloor \ge 2$ for all $p > p_0$, and
- the explicit $O(\log^2 n + k)$ additive overhead terms computed below are at most $\frac{3\varepsilon}{10} n$ for all $n > p_0$.

All inputs of the form $1^p 0 y$ with $p \le p_0$ (a finite collection of parameter values $p \in \{0, 1, \dots, p_0\}$) are decided directly by a hardcoded finite-control scan moving left-to-right at $1$ transition per cell: for any fixed $p \le p_0$, $m = 2^p \le 2^{p_0}$ is a finite constant, so the entire string $w \in \{0,1\}^{2^p}$ fits in the finite state set (size $O(2^{2^{p_0}})$). Thus the machine reads $1^p 0 c_k(w) 0 i \dashv$ in a single left-to-right pass (checking the exact block separators, padding zeros, and $|i| = p$, rejecting immediately on mismatch) and transitions to accept iff $w_{\mathrm{val}(i)} = 1$, taking at most $\min(n, n(p, k)) + 2 \le n + 2$ transitions (counting the initial move off $\vdash$ and the final halting transition).

Now suppose $p > p_0$. Note that every valid block of $c_k(w)$ begins with `1` followed by $k$ bits, so **no block contains more than $k$ consecutive `0`s**; consequently, the string $0^{k+1}$ never occurs inside any concatenation of valid blocks of $c_k(w)$.

The machine $M_{k,\varepsilon}$ operates in five phases (Phase 0 through Phase 4). Throughout, if any malformed structure or unexpected $\dashv$ is encountered, $M_{k,\varepsilon}$ executes one halting transition into the reject state.

### Phase 0: Read $1^p 0$ and stream $q_1$
Move all three heads from cell $0$ to cell $1$ ($1$ transition). Read the input prefix $1^p 0$ at $1$ transition per bit, simultaneously running the Lemma 1 transducer in finite control (tracking $\mathrm{rem} \in \{0, \dots, 5k-1\}$) and writing the $p$-bit MSB-first representation of $q_1 = \lfloor 2^p / (5k) \rfloor$ onto Tape 3 cells $1, \dots, p$.
- If $\dashv$ appears before `0`, reject ($n + 2$ transitions total, including the initial step off $\vdash$ and the final halting transition).
- When `0` is read: if $p \le p_0$ (tracked by a capped counter in finite control), switch to the hardcoded one-pass DFA above ($\le n + 2$ transitions total).
- Otherwise ($p > p_0$), step the input head onto the first cell of $c_k(w)$, write a sentinel `1` onto Tape 3 cell $p + 1$, and step Tape 3 back left onto cell $p$ (the LSB of $q_1$). Store $r_0 = \lceil \mathrm{rem}_p / k \rceil \in \{1, \dots, 5\}$ and $r_{\mathrm{pad}} = (k - (\mathrm{rem}_p \bmod k)) \bmod k$ in finite control.
- *Cost:* $p + 3$ transitions (including initial move off $\vdash$ and final step onto cell $p$).

### Phase 1a: Copy Part 1a ($q_1$ blocks) to Tape 2
Repeat until a decrement borrows past cell $1$ of Tape 3:
1. Peek the current input symbol: if $\dashv$ or `0`, reject immediately (without modifying Tape 3).
2. Decrement the $p$-bit binary counter on Tape 3 (LSB at cell $p$). If the borrow reaches $\vdash$ (cell $0$), stop Phase 1a (leaving cells $1, \dots, p+1$ of Tape 3 all equal to `1`, Tape 3's head at cell $0$, and the input head on the `1` separator of block $q_1 + 1$).
3. Copy the next block of $k + 1$ input bits (`1` followed by $k$ arbitrary bits, rejecting on early $\dashv$) verbatim onto Tape 2 moving right.

- *Malformed exit inside Phase 1a:* Suppose $M \in \{0, \dots, q_1 - 1\}$ complete blocks are copied before rejecting.
  - If rejection occurs at Step 1 (on `0` or $\dashv$), only $M$ decrements have executed (trivial for $M = 0$; bounded by $6M + (\lceil \log_2(5k(M+1)) \rceil)^2$ by Lemma 2 for $1 \le M < q_1$).
  - If rejection occurs mid-block in Step 3 (after reading a valid `1` separator for block $M + 1$ and then hitting $\dashv$), Step 2 executed $M + 1$ decrements. When $M + 1 < q_1$, Lemma 2 applied to $M' = M + 1$ bounds all $M + 1$ decrements by $6(M + 1) + (\lceil \log_2(5k(M+2)) \rceil)^2$. When $M + 1 = q_1$ ($M = q_1 - 1$), the first $q_1 - 1$ decrements are bounded by Lemma 2 and the $q_1$-th decrement ($1 \to 0$) flips bit $0$ in a single transition, giving at most $6q_1 + (\lceil \log_2(5k q_1) \rceil)^2$.
  - In every subcase, since $p + 1 + M(k+1) \le n$ and $5k(M + 2) \le 5n + 10k$ (with $M \le n / (k + 1)$), the total time including Phase 0, the partial block read, and the final halting transition is at most
    $$n + 6(M + 1) + \bigl(\lceil \log_2(5n + 10k) \rceil\bigr)^2 + k + 5 \;\le\; \left(1 + \frac{6}{k+1}\right)n + \bigl(\lceil \log_2(5n + 10k) \rceil\bigr)^2 + k + 11 \;<\; (1 + \varepsilon)\frac{6}{5}n$$
    for all $n > p_0$ (since $1 + \frac{6}{k+1} < (1 + \varepsilon)\frac{6}{5}$ for all $k \ge \max(5, \lceil 16 / \varepsilon \rceil)$ and $\varepsilon > 0$).
- *Normal exit:* Exactly $q_1$ blocks ($q_1(k+1)$ cells) reside on Tape 2 cells $1, \dots, q_1(k+1)$, and $n \ge p + 1 + q_1(k+1) > 2^p / 5 - k$, so **$p = O(\log n)$** for all remaining phases!
- *Cost:* $q_1(k+1) + 6q_1 + O(p^2)$ transitions (including the single final borrow of at most $p + 1$ transitions hitting $\vdash$).

### Gap 2 Insertion and $q_1$ Regeneration
Tape 3 holds $1^{p+1}$ at cells $1, \dots, p+1$ (followed by `0` at cell $p+2$) with its head at cell $0$.
1. Write $0^{k+1}$ onto Tape 2.
2. Scan Tape 3 right across $1^{p+1}$, copying $1^{p+1}$ onto Tape 2, then write `0`.
3. Bounce Tape 3 back and forth across $1^{p+1}$ exactly $8$ round-trips ($16$ passes), writing $(10)^{16(p+1)}$ onto Tape 2, followed by a guard `1` and the closing outer delimiter $0^{k+1}$. Thus the inner content of Gap 2 is
   $$G_2 \;=\; 1^{p+1}\,0\,(10)^{16(p+1)}\,1,$$
   which begins and ends with `1` and contains at most $1$ consecutive `0` (strictly fewer than $k+1 \ge 6$).
4. Walk Tape 3 left to cell $1$ and regenerate $q_1$ in-place on cells $1, \dots, p$ (preserving the sentinel `1` at cell $p+1$) using a $2$-cell finite-control lookahead to detect cell $p+2 = 0$ and the same Lemma 1 streaming transducer. Park Tape 3's head at cell $p$.
- *Cost:* $O(p + k)$ transitions (linear in $p$, strictly $O(\log n + k)$).

### Phase 1b: Copy Part 1b ($q_1$ blocks) to Tape 2
Execute the exact same loop as Phase 1a, copying blocks $q_1 + 1, \dots, 2q_1$ immediately after Gap 2's right $0^{k+1}$ delimiter on Tape 2.
- *Malformed exit inside Phase 1b:* If $M_2 \in \{0, \dots, q_1 - 1\}$ complete blocks are copied in Phase 1b before rejecting, the exact same $M_2 + 1 < q_1$ vs. $M_2 + 1 = q_1$ analysis as Phase 1a bounds Phase 1b by $M_2(k+1) + 6(M_2 + 1) + O(p^2 + k)$. Since $p + 1 + (q_1 + M_2)(k+1) \le n$ and $p = O(\log n)$, total time across Phases 0, 1a, Gap 2, and Phase 1b (including the halting transition) is at most
  $$n + 6(q_1 + M_2 + 1) + O(p^2 + k) \;\le\; \left(1 + \frac{6}{k+1}\right)n + O(\log^2 n + k) \;<\; (1 + \varepsilon)\frac{6}{5}n$$
  for all $n > p_0$.
- *Normal exit cost:* $q_1(k+1) + 6q_1 + O(p^2 + k)$ transitions (and now $n \ge p + 1 + 2q_1(k+1)$).

### Phase 2a, Gap 3, and Phase 2b: Copy Parts 2a and 2b ($2q_1$ blocks) to Tape 3
1. **Phase 2a (delayed FIFO):** Move Tape 3 to cell $1$ and Tape 2 one cell left onto the last cell of Part 1b. Maintain a $(k+1)$-bit FIFO buffer in finite control. At each step: read the current cell $b_2$ of Tape 2 and count consecutive `0`s in `zeros2`; if `zeros2` reaches $k + 1$, break out of the loop. Otherwise read the next input bit (rejecting on $\dashv$), append it to the FIFO, and once the FIFO holds more than $k + 1$ bits, pop its oldest bit `out_bit`, verify `out_bit == 1` whenever `blk_pos == 0` (rejecting otherwise), write `out_bit` to Tape 3, move Input right, Tape 2 left, Tape 3 right, and advance `blk_pos` modulo $k + 1$.
   - *Exact alignment (general trailing-zero count $s \in \{0, \dots, k\}$):* In Phase 2a, Tape 2 scans Part 1b right-to-left, so the boundary cell immediately before Gap 2's right $0^{k+1}$ is the leading `1` separator of block $q_1 + 1$ (giving $s = 0$ here; arbitrary $s \in \{0, \dots, k\}$ arises in Phase 3 when scanning Part 1a left-to-right). For *any* trailing-zero count $s \in \{0, \dots, k\}$, `zeros2` hits $k + 1$ after scanning all $q_1(k+1)$ cells plus $k + 1 - s$ zeros of $0^{k+1}$, when `blk_pos` equals $k - s \in \{0, \dots, k\}$ (since the breaking iteration does not increment `blk_pos`). Running **exactly $k + 1 - \text{blk\_pos} = s + 1 \in \{1, \dots, k+1\}$** flush iterations (reading input into the FIFO, popping and writing to Tape 3, moving Input right, Tape 2 left, Tape 3 right) finishes consuming all $k + 1$ zeros of $0^{k+1}$—landing Tape 2 squarely on the guard `1` at the right edge of $G_2$—and writes **exactly** $q_1(k+1)$ bits (Part 2a, blocks $2q_1 + 1, \dots, 3q_1$) to Tape 3, while the FIFO holds **exactly** block $3q_1 + 1$ (the first block of Part 2b)!
2. **Gap 3:** Write $0^{k+1}$ onto Tape 3. Scan Tape 2 left across $G_2$ and its left $0^{k+1}$ delimiter, copying every bit verbatim onto Tape 3. Because $G_2$ begins with `1`, `zeros2` hits $k + 1$ precisely after consuming the left $0^{k+1}$ delimiter, placing Tape 2 on the last cell of Part 1a and leaving Tape 3 holding Gap 3's inner content
   $$G_3 \;=\; 1\,(01)^{16(p+1)}\,0\,1^{p+1}$$
   followed by the right $0^{k+1}$ delimiter. Then verify the FIFO's leading bit is `1` and dump those $k + 1$ bits (block $3q_1 + 1$) onto Tape 3.
3. **Phase 2b:** Step Tape 2 left by $k + 1$ cells (valid since $q_1 \ge 2$). Copy input bits to Tape 3 moving Tape 2 left in lockstep until Tape 2 hits $\vdash$ (cell $0$), verifying every block separator is `1` and rejecting on early $\dashv$. This reads **exactly** the remaining $q_1 - 1$ blocks of Part 2b (blocks $3q_1 + 2, \dots, 4q_1$), ending with Tape 2 at cell $0$ and Tape 3 right after Part 2b.
- *Cost:* $2q_1(k+1) + O(p + k)$ transitions (1 transition per input bit plus $O(p + k)$ for Gap 3 and the $k+1$ FIFO steps).

### Phase 3: Scan Part 3 ($Q - 4q_1 = q_1 + r_0$ blocks)
Move Tape 2 to cell $1$ and Tape 3 one cell left onto the last cell of Part 2b. Run the exact same $(k+1)$-bit delayed FIFO scan moving Input right, Tape 2 right across Part 1a, and Tape 3 left across Part 2b, verifying every block separator is `1` until `zeros2` reaches $k + 1$ inside Gap 2's left $0^{k+1}$ delimiter, followed by the exact $k + 1 - \text{blk\_pos}$ flush iterations.
- At the end of the flush: Tape 2 sits right at the start of $1^{p+1}$ in $G_2$ (just right of Gap 2's left $0^{k+1}$); Tape 3 sits right at the right end of $1^{p+1}$ in $G_3$ (just left of Gap 3's right $0^{k+1}$); exactly $q_1$ blocks of Part 3 ($5q_1$ blocks total) have been validated; and the FIFO holds the next $k + 1$ input bits starting at block $5q_1 + 1$.
- Consume the remaining $r_0 \in \{1, \dots, 5\}$ blocks from the FIFO and input, verifying each block separator is `1`, verifying that the final $r_{\mathrm{pad}}$ bits of block $Q = 5q_1 + r_0$ are all `0`, and verifying that the immediately following symbol is the `0` separator ending $c_k(w)$.
- Rewind the input head left by the number of unread bits remaining in the FIFO ($\le k + 1$ steps), placing the input head on the first bit of $i$.
- *Cost:* $(q_1 + r_0)(k+1) + O(k)$ transitions.

### Phase 4: Read $i$, Compute Region and Distance Inside Gap 2/Gap 3, Retrieve $w_{\mathrm{val}(i)}$
All scratchpad integers use **Manchester encoding** (`0` $\mapsto$ `01`, `1` $\mapsto$ `10`) in fixed $p$-pair slots bounded on both sides by `00`. Notice that any concatenation of `01`, `10`, and `00` slot separators contains at most $4$ consecutive `0`s (`...10 00 01...`), strictly fewer than $k + 1 \ge 6$, so the outer $0^{k+1}$ delimiters remain 100% unambiguous throughout Phase 4! Moreover, the $32(p+1)$ scratch cells of $(10)^{16(p+1)}$ / $(01)^{16(p+1)}$ hold far more than the two $p$-pair slots needed on Tape 2 (`S_b`, `S_q1`, total $4p + 6$ cells) and the single $p$-pair slot needed on Tape 3 (`T_i`, later overwritten with `T_acc`, total $2p + 4$ cells).

1. **Read $i$ and check $|i| = p$:** Walk Tape 3 left past $1^{p+1} 0$ into $G_3$'s scratch zone and write `00`. Scan Tape 2 right across $1^{p+1}$ (detecting the `0` after the $(p+1)$-st `1`) in lockstep with reading $i = i_0 \dots i_{p-1}$ LSB-first from the input tape, rejecting if $\dashv$ appears before the $(p+1)$-st `1` ($|i| < p$) or does not appear on the $(p+1)$-st `1` ($|i| > p$). Write $i$ in Manchester encoding going left into slot `T_i` on Tape 3 (so reading `T_i` left-to-right yields $i$ **MSB-first**!), closed on the left by `00`.
2. **Compute `block_idx`, `off`, `q_1`, region, and distance $d$:**
   - Stream `T_i` MSB-first (left-to-right) through a mod-$k$ finite-control divider, writing $\mathrm{block\_idx} = \lfloor \mathrm{val}(i) / k \rfloor$ (width $p$ pairs, MSB-first) into slot `S_b` on Tape 2 and storing $\mathrm{off} = \mathrm{val}(i) \bmod k \in \{0, \dots, k-1\}$ in finite control.
   - Scan `T_i` right-to-left ($p$ pairs) through the Lemma 1 mod-$5k$ transducer, writing $q_1$ (width $p$ pairs, MSB-first) into adjacent slot `S_q1` on Tape 2.
   - Overwrite `T_i` with `T_acc` $= 0$ (width $p$ pairs).
   - Using at most four Manchester ripple-carry additions (`T_acc += S_q1`, plus `add_const(r_0)` for $Q = 5q_1 + r_0$), four MSB-first comparisons (`S_b < T_acc`), and at most two subtractions, classify $\mathrm{block\_idx}$ into one of the five regions and write the non-negative block distance $d$ into `S_b`:
     - **Region 1a** ($0 \le \mathrm{block\_idx} < q_1$): $d = q_1 - 1 - \mathrm{block\_idx} \le q_1 - 1$, copy $d$ to Tape 3, seek Tape 2 left past left $0^{k+1}$ of Gap 2, walk Tape 2 left $d$ blocks, read offset $k - 1 - \mathrm{off}$ from right edge of block.
     - **Region 1b** ($q_1 \le \mathrm{block\_idx} < 2q_1$): $d = \mathrm{block\_idx} - q_1 \le q_1 - 1$, copy $d$ to Tape 3, seek Tape 2 right past right $0^{k+1}$ of Gap 2, walk Tape 2 right $d$ blocks, skip leading `1`, read offset $\mathrm{off}$.
     - **Region 2a** ($2q_1 \le \mathrm{block\_idx} < 3q_1$): $d = 3q_1 - 1 - \mathrm{block\_idx} \le q_1 - 1$, keep $d$ on Tape 2, seek Tape 3 left past left $0^{k+1}$ of Gap 3, walk Tape 3 left $d$ blocks, read offset $k - 1 - \mathrm{off}$ from right edge.
     - **Region 2b** ($3q_1 \le \mathrm{block\_idx} < 4q_1$): $d = \mathrm{block\_idx} - 3q_1 \le q_1 - 1$, keep $d$ on Tape 2, seek Tape 3 right past right $0^{k+1}$ of Gap 3, walk Tape 3 right $d$ blocks, skip leading `1`, read offset $\mathrm{off}$.
     - **Region 3** ($4q_1 \le \mathrm{block\_idx} < Q$): $d = Q - 1 - \mathrm{block\_idx} \le q_1 + r_0 - 1 \le q_1 + 4$, keep $d$ on Tape 2, rewind Input head left over $p$ bits of $i$ (measured using the $p$ pairs of `S_b`) and the `0` separator onto the last cell of Part 3, walk Input head left $d$ blocks, read offset $k - 1 - \mathrm{off}$ from right edge.
   - Each step of Phase 4 setup, arithmetic, copying, and outer-delimiter seeking takes $O(p + k)$ transitions (with every Manchester slot staying strictly between the outer $0^{k+1}$ delimiters of Gap 2 and Gap 3).
3. **Manchester decrement loop:** Repeat while decrementing the $p$-pair Manchester counter $d$ returns success (before borrowing into its left `00`): move the target tape head $k + 1$ cells in the target direction. Finally read the target data bit (at most $k + 1$ transitions) and accept iff it equals `1`.
   - *Manchester decrement cost:* Flipping a `0` pair (`01` $\to$ `10`) takes $2$ transitions to read right-to-left, $1$ right + $2$ write left-to-right + $3$ left = $6$ transitions to overwrite and reposition, plus $2$ transitions later to return right: $10$ transitions per trailing `0`. Flipping the stopping `1` pair (`10` $\to$ `01`) takes $2 + 1 + 2 + 1 = 6$ transitions. Thus a decrement crossing $t$ trailing `0`s costs $10t + 6$ transitions. Since bit $t$ transitions `1` $\to$ `0` at most $\lceil d / 2^{t+1} \rceil \le d/2^{t+1} + 1$ times across $d$ decrements, total decrement time is at most
     $$\sum_{t=0}^{p-1} (10t + 6)\left(\frac{d}{2^{t+1}} + 1\right) \;\le\; d \sum_{t=0}^{\infty} \frac{10t + 6}{2^{t+1}} + \sum_{t=0}^{p-1} (10t + 6) \;=\; 16d + 5p^2 + p,$$
     plus $2p + 2$ for the single final borrow hitting `00`.
   - *Total Phase 4 cost:* Since $d \le q_1 + 4$, at most $q_1(k + 17) + O(p^2 + k)$ transitions.

### Total Upper Bound
Correctness follows directly from the exact block-alignment invariants above (every valid input lands on bit $w_{\mathrm{val}(i)}$; every invalid input fails a structural, length, separator, or padding check and rejects). For any malformed exit in Phases 2a, Gap 3, 2b, 3, or Phase 4 Step 1 after reading $L \le n + 1$ input cells, Phase 1b completed normally so $n \ge p + 1 + 2q_1(k+1)$ (hence $12q_1 \le \frac{6}{k+1}n$ and $p = O(\log n)$); since Phases 2a, 2b, and 3 advance the input head at $1$ transition per cell (plus $O(p + k)$ for Gap 3, FIFO boundaries, and reading $i$), total time including the final halting transition is at most
$$L + 12q_1 + O(p^2 + k) \;\le\; \left(1 + \frac{6}{k+1}\right)n + O(\log^2 n + k) \;<\; (1 + \varepsilon)\frac{6}{5}n$$
for all $n > p_0$. For any valid input (or rejection in Phase 4 after all $Q$ blocks are validated), the Manchester decrement loop runs at most $16d + 5p^2 + p$ transitions (plus $2p + 2$ for the final borrow), and $d \le q_1 + 4$. Summing Phases 0–4 (plus the halting transition) gives total running time at most
$$|c_k(w)| + 12q_1 + q_1(k + 17) + O(p^2 + k) \;=\; |c_k(w)| + q_1(k + 29) + O(p^2 + k) \;\le\; |c_k(w)| + q_1(k + 45) + O(p^2 + k).$$
Since $q_1 = \lfloor 2^p/(5k) \rfloor \le |c_k(w)|/(5k)$ and $|c_k(w)| \le n$, we obtain
$$|c_k(w)| + q_1(k + 45) \;\le\; \left(1 + \frac{k + 45}{5k}\right) n \;=\; \left(\frac{6}{5} + \frac{9}{k}\right) n.$$
Since $k \ge \max(5, \lceil 16 / \varepsilon \rceil)$ gives $9/k < \frac{3}{5}\varepsilon$ (half of $\frac{6}{5}\varepsilon$), and $p = O(\log n)$ ensures the $O(p^2 + k)$ additive term is at most $\frac{3}{5}\varepsilon n$ for all $n > p_0$ (with inputs having $p \le p_0$ handled in $\le n + 2$ transitions, and $n + 2 \le \frac{6}{5}n < (1 + \varepsilon)\frac{6}{5}n$ for all $n \ge 10$), $M_{k,\varepsilon}$ halts in at most $(1 + \varepsilon)\cdot \frac{6}{5}n$ transitions for all $n \ge 10$ (and at most $n + 2$ transitions for $n \le 9$). $\square$

---

## 5. Lower Bound Proof

Fix $\varepsilon > 0$, any odd integer $k \ge \lceil 16 / \varepsilon \rceil$, and **any** `2-2T1-DM` $M$ over $\{0, 1\}$ (with finite state set $Q_M$) that decides $L'_k$.

For any $p \ge 2$, let $m = 2^p$, $Q = \lceil m / k \rceil$, $n = n(p, k) = (k+1)Q + 2p + 2$, and let $T = T(n)$ be the maximum number of transitions executed by $M$ over all inputs of length $n$. Define the index of the first bit of $i$ on the input tape:
$$L_{\mathrm{pre}} \;=\; (p + 1) + (k + 1)Q + 2 \;=\; n - p + 1.$$
For each $w \in \{0, 1\}^m$ and $i \in \{0, 1\}^p$, denote $x(w, i) = 1^p 0 \, c_k(w) \, 0 \, i$.

**Claim 1 (Reaching $L_{\mathrm{pre}}$).** *For every non-constant string $w \in \{0, 1\}^m \setminus \{0^m, 1^m\}$, the run of $M$ on $x(w, i)$ must enter cell $L_{\mathrm{pre}}$ at some step $t_0(w)$ independent of $i$, satisfying $L_{\mathrm{pre}} \le t_0(w) \le T - 1$.*

*Proof.* Before the input head ever enters cell $L_{\mathrm{pre}}$, it only scans cells $0, \dots, L_{\mathrm{pre}} - 1$, which hold $\vdash 1^p 0 c_k(w) 0$ and are identical for all $i \in \{0, 1\}^p$. If $M$ halted without executing a transition scanning cell $L_{\mathrm{pre}}$, it would output the same answer for all $i \in \{0, 1\}^p$, contradicting $w \notin \{0^m, 1^m\}$ (since $x(w, i) \in L'_k \iff w_{\mathrm{val}(i)} = 1$). Thus the first step $t_0(w)$ at which the input head enters cell $L_{\mathrm{pre}}$ exists and is independent of $i$; because the head starts at cell $0$ and moves at most $1$ cell per transition, $t_0(w) \ge L_{\mathrm{pre}}$; and because at least one more transition must execute to read cell $L_{\mathrm{pre}}$, $t_0(w) \le T - 1$. $\square$

Let $D = \max_{w \notin \{0^m, 1^m\}} (T - t_0(w))$. Clearly $1 \le D \le T - L_{\mathrm{pre}}$. For each $w \in \{0, 1\}^m \setminus \{0^m, 1^m\}$, snapshot the configuration of $M$ at step $t_0(w)$ (state $q(w) \in Q_M$, work-tape head positions $h_2(w), h_3(w) \ge 0$, work-tape contents $T_2(w), T_3(w)$), and define the signature
$$\sigma(w) \;=\; \bigl(q(w),\; \delta_2(w),\; \delta_3(w),\; v_2(w),\; v_3(w),\; u(w)\bigr),$$
where:
- for $s \in \{2, 3\}$, $\delta_s(w) = \min(h_s(w), D + 1) \in \{0, 1, \dots, D + 1\}$;
- for $s \in \{2, 3\}$, $v_s(w) \in \{0, 1\}^{2D+1}$ records cell $h_s(w) + r$ of Tape $s$ for each $r \in \{-D, \dots, +D\}$ (putting `0` whenever $h_s(w) + r \le 0$);
- $u(w) \in \{0, 1\}^D$ records cell $L_{\mathrm{pre}} - r$ of the input tape $x(w, i)$ for each $r \in \{1, \dots, D\}$ (putting `0` whenever $L_{\mathrm{pre}} - r \le 0$).

**Claim 2 (Injectivity of $\sigma$).** *$\sigma$ is injective on $\{0, 1\}^m \setminus \{0^m, 1^m\}$.*

*Proof.* Suppose $\sigma(w) = \sigma(w')$. Fix any $i \in \{0, 1\}^p$ and compare the runs of $M$ on $x(w, i)$ starting at step $t_0(w)$ and on $x(w', i)$ starting at step $t_0(w')$. Both runs start in the same state $q(w) = q(w')$ with input head at cell $L_{\mathrm{pre}}$, and each halts in at most $D$ remaining transitions (since $T - t_0(w) \le D$ and $T - t_0(w') \le D$).

During at most $D$ transitions from $t_0$:
- Every input cell scanned has index $\ge L_{\mathrm{pre}} - (D - 1) \ge L_{\mathrm{pre}} - D$. For indices $\ge L_{\mathrm{pre}}$, both inputs contain $i \dashv$ identically. For indices $L_{\mathrm{pre}} - r$ with $1 \le r \le D$, $L_{\mathrm{pre}}$ is independent of $w$, so both inputs either scan $\vdash$ (if $L_{\mathrm{pre}} - r = 0$) or scan the identical bit $u(w)_r = u(w')_r$ (if $L_{\mathrm{pre}} - r \ge 1$).
- On each work tape $s \in \{2, 3\}$, every cell read or written has relative offset $r \in \{-(D-1), \dots, D-1\} \subseteq \{-D, \dots, D\}$ from $h_s$. Since $\delta_s(w) = \delta_s(w')$, the head hits $\vdash$ at relative offset $r \in \{-D, \dots, 0\}$ in one run iff it does so in the other (namely iff $r = -\delta_s$ with $\delta_s \le D$). Every non-marker cell at offset $r$ starts with the identical bit $v_s(w)_r = v_s(w')_r$.

By induction on the remaining step index $t = 0, 1, \dots, D$, the two runs occupy the same state, execute the same transitions, perform the same writes on corresponding relative work-tape cells, and halt in the same accept/reject state. Hence $w_{\mathrm{val}(i)} = w'_{\mathrm{val}(i)}$ for all $i \in \{0, 1\}^p$, so $w = w'$. $\square$

*(Remark: For doubly-infinite work tapes, drop $\delta_2, \delta_3$ completely; the exact same proof holds with an even smaller bound $|Q_M|\cdot 2^{5D+2}$.)*

**Counting bound.** Counting possible values of $\sigma(w)$ yields
$$2^m - 2 \;\le\; |Q_M|\,(D + 2)^2 \cdot 2^{2D+1} \cdot 2^{2D+1} \cdot 2^D \;=\; |Q_M|\,(D + 2)^2 \cdot 2^{5D + 2}.$$
If $D \ge m$, then $T \ge L_{\mathrm{pre}} + D \ge 2m > \frac{6}{5} n$ for all sufficiently large $p$. Otherwise $D < m$; taking base-$2$ logarithms (using $2^m - 2 \ge 2^{m-1}$ for $m \ge 4$) gives
$$5D + 2 + 2\log_2(m + 2) + \log_2 |Q_M| \;\ge\; m - 1,$$
whence
$$D \;\ge\; \frac{m - 3 - \log_2 |Q_M| - 2\log_2(m + 2)}{5}.$$
Since $L_{\mathrm{pre}} = p + 3 + (k+1)\lceil m/k \rceil \ge m + p + 3$, we conclude
$$T(n) \;\ge\; L_{\mathrm{pre}} + D \;\ge\; \frac{6}{5} m - \frac{2\log_2(m+2) + \log_2 |Q_M| + 3}{5}.$$
On the other hand, $n = (k+1)\lceil m/k \rceil + 2p + 2 \le (1 + 1/k)m + k + 2p + 3$. Because $k \ge \lceil 16 / \varepsilon \rceil > 2 / \varepsilon$, we have
$$(1 - \varepsilon)\left(1 + \frac{1}{k}\right) \;<\; 1 - \frac{\varepsilon}{2} + \frac{1}{k} - \frac{\varepsilon}{k} \;<\; 1 - \frac{\varepsilon}{2} + \frac{\varepsilon}{2} \;=\; 1$$
(indeed, cross-multiplying by $k$: $k > (1/\varepsilon - 1)$ holds strictly since $k \ge 16/\varepsilon$). Thus $\frac{6}{5} m - O(\log m) \ge (1 - \varepsilon)\frac{6}{5}n$ for all sufficiently large $p$, so for every sufficiently large $p$ there exists an input $x$ of length $n(p, k)$ on which $M$ executes at least $(1 - \varepsilon)\frac{6}{5}n(p, k)$ transitions. $\square$

---

## 6. Scope and Non-Claims

- **Open Problem 1 settled:** We prove the exact analog of Theorem 2.1 of Ben-Amram, Christensen, and Simonsen (2012) for binary-alphabet `2-2T1-DM`s (two-way read-only input tape, two semi-infinite read-write work tapes over $\{0, 1\}$ with `0` as blank, head moves in `{L, R, S}` matching Papadimitriou `[27]` as cited on p. 6 of the paper), establishing matching $(1 \pm \varepsilon)\frac{6}{5}n$ upper and lower bounds for the prefixed family $\{L'_k\}$ and refuting linear speedup for `2-2T1-DM`s.
- **Unprefixed $L_k$ (not claimed):** For the original unprefixed family $L_k = \{c_k(w)0i \mid w\sharp i \in L\}$ of Definition 2.3, our lower-bound proof yields $(1 - \varepsilon)\frac{6}{5}n$ on infinitely many inputs while the paper's `1-2T1-DM` upper bound yields $(1 + \varepsilon)\frac{3}{2}n$; determining the exact optimal leading constant for unprefixed $L_k$ on a `2-2T1-DM` is not claimed here.
- **Strictly `{L, R}` moves without stay-put (upper bound not claimed):** Our lower bound holds for both `{L, R}` and `{L, R, S}` and even for doubly-infinite work tapes; our upper-bound machine uses `{L, R, S}` head moves (as does the paper's Lemma 2.4 construction).
- **Other open problems in Section 4 (not claimed):** Open Problems 2–5 of *CJTCS* 2012/7 (arbitrarily high time complexity, weak linear speedup conjecture, Storage Modification Machines with unbounded alphabet, and unit-cost RAM word-length speedup) remain open and are not addressed here.
- **Verification note:** Not externally peer-reviewed and not formalized in Lean 4; computationally audited via exact-integer `verify.py` (including literal `2-2T1-DM` tape simulation across all phases and signature-injectivity/mutation checks).
