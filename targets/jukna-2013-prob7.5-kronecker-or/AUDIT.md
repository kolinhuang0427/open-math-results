# Blind Adversarial Audit — `targets/jukna-2013-prob7.5-kronecker-or`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, plus primary sources Jukna–Sergeev 2013 `linear-final.pdf` pp. 43, 68–70, 108 and Chistikov–Iván–Lubiw–Shallit `arXiv:1509.07588v2`)
- **Timestamp (UTC):** `2026-12-12T02:56:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`linear-final.pdf`, §7 Problem 7.5, p. 108 & §3.6 Thms 3.19–3.20, p. 43):**
   - Verbatim match to Jukna–Sergeev (2013) Problem 7.5 (*"Does $L(A \otimes B) \geqslant r \cdot L(B)$ hold?"* for $L \in \{\mathrm{SUM}, \mathrm{OR}\}$, $r = L$-rank of $A$). Correctly documents the p. 108 typo `$|A|/k^2$` vs. Theorem 3.20's `|B|/(k \cdot l)` on p. 43, confirms $\mathrm{OR}_d$ means depth $\le d$ (§1.2), and confirms Theorem 3.19 uses term-rank $\mathrm{tr}(A) \ge \mathrm{rk}_\vee(A)$ for depth $2$.
   - Confirmed against CILS17 (`arXiv:1509.07588v2`) and Jukna's updates page (`comment4.html`) that Problem 7.5 for $L = \mathrm{OR}$ had only been resolved up to an $O(\log(mn))$ factor ($\mathrm{OR}(A \otimes B) \ge \mathrm{rk}_\vee^*(A) \cdot \mathrm{OR}(B)$).

2. **Proof Audit (`COUNTEREXAMPLE.md` Lemmas 1–4, Theorem 1(1)–(2), Theorem 2):**
   - **Lemma 1 ($\mathrm{PG}(2, q)$ symmetric $(2,2)$-free matrix $H_q$):** Airtight. Symmetry, constant row/col weight $q + 1 \ge 3$, $|H_q| = (q+1)(q^2+q+1)$, and $(2,2)$-freeness ($\dim(\mathbf{v}_1^\perp \cap \mathbf{v}_2^\perp) = 1$) all verified.
   - **Lemma 2 ($\mathrm{OR}(M \otimes H_q) \ge \mathrm{rk}_\vee(M) \cdot |H_q|$ for any $M$ with no zero rows):** Airtight. Checked all edge cases (no input equals any output since $|\mathrm{types}(y_{a,i})| = q + 1 \ge 3 > 1 = |\mathrm{types}(x_{b,j})|$; output-to-output edges, direct input-to-output edges, fanin-1/constant-0 gates, and parallel edges all preserve pairwise disjointness of $W_{i,j}$ and the cover property $\{R_w : w \in W_{i,j}\}$).
   - **Lemma 3 (3-layer upper bound $\mathrm{OR}(M \otimes H_q) \le \mathrm{OR}_3(M \otimes H_q) \le (R(q+1) + |P| + |Q|) N$):** Airtight via the Boolean-semiring mixed-product identity $(P \otimes I_N)(I_R \otimes H_q)(Q^\top \otimes I_N) = (PQ^\top) \otimes H_q$.
   - **Lemma 4 ($\mathrm{rk}_\vee(C_n) > \log_2 n$, $\mathrm{rk}_\vee(C_4) = 4$, explicit $12$-rectangle cover of $C_4 \otimes C_4$ with $|P| = |Q| = 48$, and probabilistic bound $\mathrm{rk}_\vee(C_n \otimes C_n) \le \lceil 64 \ln n \rceil$):** Airtight. LYM antichain bound, $3$ perfect matchings of $K_4$ ($12$ rectangles), and strict union bound $n^4 (15/16)^{\lceil 64 \ln n \rceil} < n^4 e^{-4\ln n} = 1$ all verified.
   - **Theorem 1(1)–(2):** Exact arithmetic verified for $q = 29$ ($N = 871$, $|H_{29}| = 26{,}130$):
     - Unequal-size symmetric $(C_4, C_4 \otimes H_{29})$: $\mathrm{OR}(A \otimes B) \le \mathrm{OR}_3(A \otimes B) \le 397{,}176 < 418{,}080 \le \mathrm{rk}_\vee(A) \cdot \mathrm{OR}(B)$ (ratio $\le 19/20$, valid for all $d \ge 3$ and unbounded depth).
     - Equal-size symmetric $3{,}484 \times 3{,}484$ $(I_{871} \otimes C_4, C_4 \otimes H_{29})$: $\mathrm{rk}_\vee(I_{871} \otimes C_4) = 3{,}484$ cleanly proved; $\mathrm{OR}_3(A' \otimes B) \le 345{,}940{,}296 < 364{,}147{,}680 \le \mathrm{rk}_\vee(A') \cdot \mathrm{OR}(B)$ (ratio $\le 19/20$).
   - **Theorem 2:** Airtight asymptotic proof driving $\mathrm{OR}(A_n \otimes B_n) / (\mathrm{rk}_\vee(A_n)\cdot\mathrm{OR}(B_n)) \le (\lceil 64 \ln n \rceil + 1)/(\log_2 n)^2 = O(1/\log n) \to 0$, matching CILS17's $\Omega(1/\log n)$ lower bound ($\mathrm{rk}_\vee^*(C_n) \ge 4(1-1/n) \ge 2$, $\mathrm{rk}_\vee(C_n) = O(\log n)$) up to a constant factor.

3. **Verification (`verify.py`):**
   - Pure Python stdlib, strictly zero-float integer arithmetic (no `float`, no `/`).
   - Executed `.venv/bin/python -B -W error -u targets/jukna-2013-prob7.5-kronecker-or/verify.py`: exits `0`, prints `PASS`. Exhaustively checks $\mathrm{rk}_\vee(C_4) = 4$, $C_4 \otimes C_4 = P Q^\top$, primality of $29$, symmetry and $(2,2)$-freeness of $H_{29}$ ($378{,}885$ row pairs), wire count $397{,}176$, full end-to-end reachability of all $13{,}936$ outputs via $13{,}936$-bit integer bitmasks, and both exact refutation inequalities.
   - *(Non-blocking cosmetic nit: `verify.py` L16 comment says "every node has out-degree >= 3" whereas output nodes have out-degree 0, as `COUNTEREXAMPLE.md` L156 states accurately.)*

## What Is NOT Established

Accurately delimited in `COUNTEREXAMPLE.md` §4: does not determine exact values of $\mathrm{OR}(C_4 \otimes H_{29})$ or $\mathrm{OR}(A \otimes B)$, does not address fanin-2 gate count, and does not alter the true depth-2 inequality of JS13 Theorem 3.19.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
