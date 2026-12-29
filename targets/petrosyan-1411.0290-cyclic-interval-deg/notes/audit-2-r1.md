# Blind Independent R1 Audit: `petrosyan-1411.0290-cyclic-interval-deg`

- **Auditor:** `@audit-2` (independent Pro auditor, blind R1 re `#3808`; strictly blind to Gate 2/3 receipts)
- **Target:** `targets/petrosyan-1411.0290-cyclic-interval-deg/`
- **Primary Source Checked:** P. A. Petrosyan & S. T. Mkhitaryan, *"Interval cyclic edge-colorings of graphs"*, `arXiv:1411.0290v1` (2014-11-02; *Discrete Mathematics* 339(7):1848–1860, 2016), `Article.tex` downloaded directly from `https://arxiv.org/e-print/1411.0290` (SHA-256 `51270da80f06f2459b6b0d70e8f3c1ac132bda00c4bd9bc0fe8e98d7ee039fc7`, inspected L80–160, L1410–1515, L1585–1640, then `/tmp/pet_src` deleted).
- **Files Audited (exact SHA-256 digests):**
  - `TARGET.md`: `52c45a5ad3708f16045b7ed974539b1fdd8a65f06d554ecbc9f5eeb4f21a4d35`
  - `PROOF.md`: `8bd997119b2cb098109a6d3bee5c6134fb33bfdc6fc7e3598748e09963e42aa4`
  - `verify.py`: `dea6ed974a46dd05e26b66d0040737ee2790f33fbdca314da899563be32c7a75`
- **Verdict:** **`R1 PASS`** — **0 blocking defects (`B*`)**, **0 non-blocking defects (`N*`)**, **Strict L15 PASS**.
- **Classification Label:** `written proof, internally audited` (supported by exact integer/bitmask verifier `verify.py`).

---

## 1. Primary-Source Fidelity & Strict L15

- **Exact definitions (`Article.tex` L98–105, L124–125):** Finite, simple, undirected graphs; proper edge-coloring using all colors $1, \dots, t$ such that the colors incident to every vertex $v$ form $d_G(v)$ consecutive colors modulo $t$.
- **Exact statement of Problem 6 (`Article.tex` L1610–1613):** *"Is there a connected graph $G$ such that $4 \le \Delta(G) \le 11$ and $G \notin \mathfrak{N}_c$?"*
- **Strict L15 completeness:** Problem 6 is purely existential. Exhibiting the connected simple graph $G = K_5^{\star 7}$ ($|V| = 13, |E| = 18, \Delta(G) = 8 \in [4, 11]$) and proving $G \notin \mathfrak{N}_c$ settles Problem 6 completely (`YES`). Moreover, `PROOF.md` proves $K_5^{\star m} \notin \mathfrak{N}_c$ for every $m \ge 7$ (every $\Delta = d \ge 8$), proves sharpness ($K_5^{\star 6} \in \mathfrak{N}_c$ via an explicit cyclic interval $7$-coloring), and honestly notes that $4 \le \Delta(G) \le 7$ remains open.

---

## 2. Line-by-Line Mathematical Audit

- **Construction (§1) — PASS:** $K_5^{\star m}$ matches `Article.tex` L1423–1431 verbatim; for $m = 7$, $|V| = 13$, $|E| = 18$, connected, simple, degree sequence $[8, 5, 4^4, 1^7]$, $\Delta = 8 \in [4, 11]$.
- **Reduction & Parity-of-Coverage Lemma (§2) — PASS:** Properness at $u$ forces $t \ge d_G(u) = m + 1 \ge 8$, so no $t \le 7$ case exists. Restricting to $H = K_5 + v_1 u$ preserves all incident sets $S_1, \dots, S_5$ ($|S_1| = 5$, $|S_2| = \dots = |S_5| = 4$), pairwise intersections $S_i \cap S_j \neq \emptyset$, and color count $t' = |\bigcup_{i=1}^5 S_i| \le |E(H)| = 11$. Every $K_5$ edge contributes $2$ to $m(c)$ and $v_1 u$ contributes $1$ to $m(c^*)$, giving $m(c) \equiv \mathbf{1}_{c = c^*} \pmod 2$. The dichotomy $t' < t$ vs $t' = t$ exhausts every $t \ge 8$ (all $t \ge 12$ and proper-subset colorings for $8 \le t \le 11$ fall in Case 1; full-support $t \in \{8, 9, 10, 11\}$ fall in Case 2).
- **Case 1: $t' < t$ (§3) — PASS:** Rotating a missing color to $t - 1$ unwraps every $S_i$ into an ordinary integer interval; translating gives $S_1 = \{0, 1, 2, 3, 4\}$ and $(1 + x^4) P(x) = L_{c^*}(x) = 1 + x^5 + x^{c^*}(1 + x)$ in $\mathbb{F}_2[x, x^{-1}]$. Because the lowest-degree term of $1 + x^4$ is $1$, $P(x)$ cannot have negative-degree terms, so $P(x) \in \mathbb{F}_2[x]$. Checked all 5 remainders/quotients for $c^* \in \{0, 1, 2, 3, 4\}$ by hand: only $c^* = 0$ ($P(x) = x$) and $c^* = 4$ ($P(x) = 1$) are divisible, both giving $P(1) = 1 \neq 4 \equiv 0 \pmod 2$, contradiction.
- **Case 2: $t' = t \in \{8, 9, 10, 11\}$ (§4) — PASS:**
  - **$t = 8$:** Every length-4 arc in $\mathbb{Z}_8$ hits each antipodal pair $\{c, c + 4\}$ once, forcing $m(2) + m(6) = 5$ and $m(3) + m(7) = 5$, so $c^* \in \{2, 6\} \cap \{3, 7\} = \emptyset$, contradiction.
  - **$t = 9$:** Setting $z = x^4$ ($x = z^7, x^5 = z^8$) gives an automorphism of $\mathbb{F}_2[x]/(x^9 - 1)$ reducing to $(1 + z)(P(z^7) + Q_{c^*}(z)) = 0$ with $Q_{c^*}(z) = z^8 + z^{7c^*+7} + z^{7c^*+8}$ and kernel $\{0, A\}$. Checked all 5 values of $c^* \in \{0..4\}$: Hamming weights of $Q_{c^*}, Q_{c^*} + A$ lie in $\{1, 3, 6, 8\}$, disjoint from $\mathrm{wt}(P(x)) \in \{0, 2, 4\}$.
  - **$t = 10$:** Checked $\Sigma_R \in \{10, 12\}$; $\Sigma_R = 12$ yields $m(1) = m(2) = m(3) = 1$; $\Sigma_R = 10$ forces $m(c) = 2$ on $R$, exactly two of $S_2..S_5$ in $\{A, B\}$, and all three subcases (`2A+0B`, `0A+2B` by reflection $c \mapsto (4-c)\bmod 10$, `1A+1B`) force $m(0) = m(4) = 3$, contradiction.
  - **$t = 11$:** $21 = \sum m(c) \ge 10 \cdot 2 + 1 = 21$ forces $m(c^*) = 1$ and $m(c) = 2$ elsewhere, hence $\sum_{i=2}^5 |S_i \cap S_1| = 4$, so every $S_i$ ($i = 2..5$) meets $S_1$ in exactly $1$ color and therefore lies in $\{\{4, 5, 6, 7\}, \{8, 9, 10, 0\}\}$, forcing $(m(0) - 1) + (m(4) - 1) = 4 > 2$, contradiction.

---

## 3. Verifier Execution, AST Audit & Independent Check

Command run:
```text
.venv/bin/python -B -W error -u targets/petrosyan-1411.0290-cyclic-interval-deg/verify.py
```

Verbatim stdout (exit code `0`, stderr empty):
```text
TEST 1 PASS: K_5^{*7} simple, connected, |V|=13, |E|=18, Delta=8 in [4,11]
TEST 2 PASS: All algebraic steps of PROOF.md (linear, t=8,9,10,11) verified
TEST 3 PASS: Exhaustive edge-coloring confirms H uncolorable (linear t=5..11, cyclic t=8..11)
TEST 4 PASS: Interval-tuple + parity-of-coverage gives 0 solutions for t=8..12
TEST 5 PASS: Sharpness verified — explicit cyclic interval 7-coloring of K_5^{*6} (Delta=7)
PASS
```

- External AST check: `EXT_AST: imports=['collections'] floats=0 divs=0 binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mod', 'Mult', 'RShift', 'Sub']` (exact integer/bitmask arithmetic, zero floats, zero division).
- Independent parity-of-coverage brute-force check over all cyclic interval 5-tuples (including $t' < t$) confirmed `sols=0` for every $t \in \{8, 9, 10, 11, 12\}$ and `sols=9` at $t = 7$.
