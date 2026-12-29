# Blind Pro R1 Audit — `behsaz-1008.3208-gp-vertex-cover`

- **Auditor:** `audit-3` (Blind Pro R1; `targets/behsaz-1008.3208-gp-vertex-cover/notes/` and prior board messages on this target were **never read**).
- **Target:** `arXiv:1008.3208v1` (*Australasian Journal of Combinatorics* **40**:253–264, 2008) — B. Behsaz, P. Hatami, E. S. Mahmoodian, *"On minimum vertex cover of generalized Petersen graphs"*, `main.tex:L862–864`:
  > For all $n$ and $k$, $\beta(P(n,k))\leq n+\lceil\frac{n}{5}\rceil$.
- **Verdict:** **PASS** — **`written proof, internally audited`** (`0` blocking issues, `2` cosmetic nits `N1`–`N2`).
- **Verification Command:** `.venv/bin/python -B -W error -u targets/behsaz-1008.3208-gp-vertex-cover/verify.py` (exit `0`, empty stderr, `ALL SUITES PASS`, stdlib-only zero-float / zero-`/` AST with `48` assertions).

---

## 1. Audited Artifacts & SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/behsaz-1008.3208-gp-vertex-cover/TARGET.md` | `c487b798150009c2944a2bee45d94fef54e2634f01220e210d94724ef95130a2` |
| `targets/behsaz-1008.3208-gp-vertex-cover/PROOF.md` | `ff89e9cea0497b0aa4d911fb9176ae511a39dbadaca5ddaf947fe95d806e0fa8` |
| `targets/behsaz-1008.3208-gp-vertex-cover/verify.py` | `6e4d640fb2b1fdaaf49d841a502ea0a9e2e65a51c85fe5707e591924b2e4a6b3` |
| `tools/.arxiv_cache/eprint/1008.3208.src` | `a78229315681529b4022f259f2a1a0da93e54c9b1be71fb568263b1e20c4629e` |

---

## 2. Primary-Source Statement Fidelity & `CHARTER.md` L15 Check

Unpacked `tools/.arxiv_cache/eprint/1008.3208.src` (`main.tex`, 948 lines) directly and checked verbatim:

1. **Conjecture (`main.tex:L862–864` & abstract `L88–89`):** Matches `TARGET.md` L17–19 and `PROOF.md` L7 verbatim.
2. **Definitions (`main.tex:L80–89, L93–115`):** Generalized Petersen graph $P(n, k)$ for natural numbers $n > 2k$ (hence $k \ge 1, n \ge 3$), $2n$ vertices $\{u_i, v_i : i \in \mathbb{Z}_n\}$, $3n$ edges $\{u_i u_{i+1}, u_i v_i, v_i v_{i+k}\}$, minimum vertex cover $\beta(P(n, k)) = 2n - \alpha(P(n, k))$. Exact identity $\beta(P(n, k)) \le n + \lceil n/5 \rceil \iff \alpha(P(n, k)) \ge \lfloor 4n/5 \rfloor$ verified for all $5$ residues mod $5$.
3. **`CHARTER.md` L15 completeness:** **Complete.** Settles the entire conjecture for **all** pairs $(n, k)$ with $n > 2k \ge 2$, completely self-contained with zero external black boxes (not relying on `1008.2583v2`).

---

## 3. Adversarial Mathematical Audit of `PROOF.md`

Every lemma, congruence, boundary case, and inequality was checked line-by-line:

1. **Lemma 1 (Circle-Packing Lower Bound, `PROOF.md` L22–43):** **Airtight.**
   - $0 \le L_1 + L_2 \le 2\lfloor n/2 \rfloor \le n$ guarantees $[0, L_1) \cap [L_1, L_1 + L_2) = \emptyset$, blocking all spoke conflicts.
   - Outer-edge and inner-edge conflicts are ruled out by $|y - x| \le L_j - 1 < n/2$ (including the degenerate $b = 0 \implies L_2 = 0 \implies J_t = \emptyset$ case).
   - Translation $t \mapsto (ai + t) \bmod n$ is a bijection on $\mathbb{Z}_n$ with **no coprimality assumption** on $(a, n)$, giving $\sum_{t=0}^{n-1} |S_t| = n(L_1 + L_2)$ and hence $\alpha(P(n, k)) \ge L_1 + L_2$.
2. **Lemma 2 (Explicit $P(n, 2)$ bound, `PROOF.md` L45–68):** **Airtight.**
   - Verified all $5$ residues $s \in \{0, 1, 2, 3, 4\}$ for $n = 5q + s$ ($q \ge 1$): $|U| + |V| = \lfloor 4n/5 \rfloor$, $U \cap V = \emptyset$, outer wraparound gaps $\in \{2, 3, 4\}$, inner non-wraparound gaps $\neq 2$, inner wraparound gaps $s + 4 \ge 4$, and tail element checks for $s = 2, 3, 4$.
3. **Base Cases ($n = 3, 4$) & Case 1 ($n$ even, $k$ odd, `PROOF.md` L73–78):** **Airtight.** ($P(3,1)$ witness $\{u_0, v_1\}$ of size $2 = \lfloor 12/5 \rfloor$; bipartite parity split of size $n$ for $n$ even, $k$ odd.)
4. **Case 2 ($n$ odd, $2k < n \le 3k$, `PROOF.md` L80–125):** **Airtight.**
   - *Subcase 2a ($r = 1$, $n = 2k+1$):* $\gcd(k, n) = 1$; explicit edge-preserving bijection $\phi : P(n, 2) \xrightarrow{\sim} P(2k+1, k)$ swaps outer/inner cycles, reducing to Lemma 2.
   - *Subcase 2b ($r = n - 2k \ge 3$ odd, $3r \le n$):* Verified $t_{\mathrm{res}} \le t \le n/r$, $t > n/r - 4$, integrality of $a = (n - t)/2 \in [1, (n-1)/2]$ and $b = (n + tr)/4 \in [1, n/2]$, congruence $4b \equiv 4ak \pmod n$ with $\gcd(4, n) = 1 \implies ak \equiv b \pmod n$, algebraic endpoint bound (2) for $h(r) = n/r + 2r$ (zero calculus), and all subcases:
     - $n \le 75$: exhaustively verified in `verify.py` Suite 2 (`circle_pack_witness` through $n \le 81$).
     - $r = 3, n > 75$: $4(a + b) > \frac{16n}{5} + \frac{2n - 60}{15} > \frac{16n}{5}$.
     - $k$ even, $r \ge 5, n > 75$: exact partition at $15r \ge n + 30$ ($t = 3$ valid since $3r \le n$) vs $5 \le r < \frac{n}{15} + 2$ ($r_2 > 5$, $h(5), h(r_2) < \frac{2n}{5} + 4$).
     - $k$ odd, $r \ge 5, n > 75$: exact 3-way partition into $5r > n$ (invoking Case 4b bound $\alpha \ge \frac{3n + r - 2}{4} > \frac{4n}{5} - \frac{1}{2} > \lfloor 4n/5 \rfloor - 1 \implies \alpha \ge \lfloor 4n/5 \rfloor$ by integrality!), $5r \le n \land 25r \ge n + 50$ ($t = 5 \equiv 1 \pmod 4$ valid since $5r \le n$), and $5 \le r < \frac{n}{25} + 2$ ($r_2 > 5$ precisely for $n > 75$, $h(5), h(r_2) < \frac{2n}{5} + 4$).
5. **Case 3 ($n$ even, $k$ even, $2k < n \le 3k$, `PROOF.md` L127–135):** **Airtight.** $a = n/2 - 1$ gives $ak \equiv n - k \pmod n$, $L_1 + L_2 = n/2 + k - 1 \ge 5n/6 - 1 \ge 4n/5$ for $n \ge 30$; $6 \le n \le 28$ exhaustively verified in `verify.py` Suite 3 (through $n \le 80$).
6. **Case 4 ($n > 3k, n \ge 5$, `PROOF.md` L137–178):** **Airtight.**
   - *Subcase 4b ($n$ odd, $k$ odd):* Exact inner-edge count $1 + (k - 1)/2 = (k + 1)/2$ inside $V_{\mathrm{rem}}$ holds for **all** odd $n > 2k$, odd $k$ (justifying its reuse in Subcase 2b!), yielding $\alpha \ge n - (k + 1)/2 \ge \lfloor 4n/5 \rfloor$ for all $n > 3k$ ($n \ge 10$ algebraically; $n \in \{5, 7, 9\}$ forcing $k = 1$).
   - *Subcase 4c ($k = 2$):* Lemma 2.
   - *Subcase 4d ($k \ge 4$ even, $n = 2kq + r > 3k$):* Verified outer deletion count ($c_{\mathrm{out}} = q$ if $r = 0$, $\le q + 1$ if $r \ge 1$), exact inner wraparound deletion count ($c_{\mathrm{in}} = 0$ if $r = 0$, $\le k/2 - 1$ if $1 \le r < k$, $\le k/2$ if $k \le r < 2k$), all algebraic reductions ($r = 0$; $1 \le r < k$ for $k \ge 6$ and $k = 4, q \ge 3$; $k \le r < 2k$ for $q \ge 2, k \ge 6$, $q = 1, k \ge 20$, and $k = 4, 3q + r \ge 15$), and **100% coverage** of the finite residual set ($k \in \{4, 6, \dots, 18\}$ even with $3k < n < 4k$, plus $k = 4, n \in \{17, 18, 19, 20, 21, 22, 23, 28, 29\}$) in `verify.py` Suite 4.

---

## 4. Cosmetic Non-Blocking Nits (`N1`–`N2`)

- **`N1` (`PROOF.md` L142):** In Subcase 4b, when $k = 1$, the set $\{n - k + 1, n - k + 3, \dots, n - 2\}$ is empty ($n > n - 2$), and the count formula $\frac{(n - 2) - (n - k + 1)}{2} + 1 = \frac{k - 1}{2} = 0$ still holds identically.
- **`N2` (`verify.py` L23–25 & `TARGET.md`):** `verify.py`'s self-check imports `math` (used solely for integer `math.gcd` on L188; external AST check confirmed zero floats, zero `/`, and `math.gcd` as the only `math` call). `TARGET.md` does not yet list file SHA-256 digests (recorded in §1 above).

---

## 5. Verifier Execution, AST Audit & Clean-Room Verification

1. **Verbatim execution of `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/behsaz-1008.3208-gp-vertex-cover/verify.py`
   - Exit status: `0` (empty stderr), stdout:
     ```text
     AST_BAD: []
     Suite 1 (Equivalence, base cases, Case 1): PASS
     Suite 2 (Lemma 2, Subcase 2a iso, Subcase 2b 570 pairs): PASS
     Suite 3 (Case 3 even-even 2k<n<=3k, 133 pairs): PASS
     Suite 4 (Subcase 4b 419 pairs, Subcase 4d 693 pairs & all residuals): PASS
     ALL SUITES PASS
     ```
2. **External AST audit:** Stdlib-only (`ast`, `math` [`math.gcd` only]), `0` float/complex constants, `0` `/`, `48` substantive assertions.
3. **Independent clean-room verification:** Built a completely independent Python verifier implementing the exact 13-branch case dispatch of `PROOF.md` (with direct $3n$-edge independence verification) across **all `5,550` pairs $(n, k)$ with $3 \le n \le 150$ and $2k < n$** (`base_3: 1`, `case1: 1406`, `case2a: 73`, `case2b_small_or_r3: 247`, `case2b_even_t3: 261`, `case2b_even_maxt: 51`, `case2b_odd_4b: 145`, `case2b_odd_t5: 148`, `case2b_odd_maxt: 24`, `case3: 469`, `case4b: 925`, `case4c: 144`, `case4d: 1656`) — **5,550 / 5,550 PASS** with zero failures.
