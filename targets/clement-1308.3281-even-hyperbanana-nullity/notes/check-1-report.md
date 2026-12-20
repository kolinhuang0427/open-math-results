# `check-1` Report: `clement-1308.3281-even-hyperbanana-nullity`

**Verdict: `PASS`**

- **Target:** Christopher Clement, Audrey Lee-St. John, and Jessica Sidman, *"Hyperbanana Graphs"*, `arXiv:1308.3281v1` (*CCCG 2013*), Section 5 (*Conclusions and Future Work*), Conjecture (`hyperbananasCCCG13arxiv.tex`, L670–673).
- **Files checked:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1308.3281.src` (`hyperbananasCCCG13arxiv.tex`). None of the author's files were modified.

## 1. Primary Statement & `CHARTER.md` L15 Check

- **Verbatim match:** Extracted `hyperbananasCCCG13arxiv.tex` from `tools/.arxiv_cache/eprint/1308.3281.src`:
  - Section 5 (L664–673): matches `TARGET.md` L15–17 verbatim (*"The even hyperbanana $H^+_{d,b} \in \mathbb{R}^d$ where $d = 2b$ and $b \geq 2$ has a rigidity matrix with nullity exactly $\binom{d+1}{2} + \binom{b}{2}$."*).
  - Section 3.2 Definition (L368–370) and Theorem proof (L438 `|E^+(V')| <= |V_2'|`, L485 `|W'| + |W| = |V_2'| >= |E^+(V')|`): confirms unambiguously that $E^+$ is a matching of $b = d/2$ edges connecting $b$ distinct vertices of $V_1$ to $b$ distinct vertices of $V_2$ (taking $V_2' = \{v\}$ forces $\deg_{E^+}(v) \le 1$, and symmetrically for $V_1$).
  - Section 5 L668 (*"randomized embeddings of even hyperbananas"*) confirms generic embeddings (minimum nullity / maximum rank over $(\mathbb{R}^d)^{5b}$).
- **`CHARTER.md` L15:** Complete, unconditional, self-contained proof for **all** integers $b \ge 2$ ($d = 2b$).
- **Proof inspection:** Checked every step of `PROOF.md` by hand (no gaps found):
  - Edge count $|F| = 2\binom{d}{2} + 2db + b = 2d^2 - \frac{d}{2} = d|V| - \binom{d+1}{2}$.
  - Lemma 1 (`K_d` in $\mathbb{R}^d$): well-definedness, injectivity via $W^\perp$ of dimension $1$ and $\langle \mathbf{n}, A\mathbf{n} \rangle = 0$, surjectivity via row independence $\sum_{j \ne i} \omega_{ij}(\mathbf{p}_i - \mathbf{p}_j) = \mathbf{0}$.
  - Lemma 2 (`B_{d,b}(s)`): basis property of $\{\mathbf{p}_u - \mathbf{p}_v : v \in V_s\}$ under $\mathbf{p}_u \notin \operatorname{aff}(\mathbf{p}_{V_s})$.
  - Step 1: density of $\mathcal{O}'$ (where $V_1, V_2, U$ are each affinely independent; $\sum$ of squared $(b-1)\times(b-1)$ minors is nonzero since $b-1 < 2b$), $\dim \mathfrak{so}_W(d) = \binom{b+1}{2}$, rank-nullity giving $\dim \mathcal{S}(\mathbf{p}) \ge \binom{b+1}{2} - b = \binom{b}{2}$, injectivity of $\Xi(T, A) = T + \Psi(A)$ on $\mathcal{O}'$, and closedness of $\{\operatorname{rank} M_F(\mathbf{p}) \le r\}$ yielding the universal lower bound for all $\mathbf{p} \in (\mathbb{R}^d)^{5b}$.
  - Step 2: explicit $\{0, 1, 2\}$-embedding $\mathbf{p}^*$ separated by $\sigma(\mathbf{x}) = \sum_{r=b}^{2b} x_r \in \{0, 1, 2\}$, affine independence of $U, V_1, V_2$, exact reduction of $E^+$ constraints to $-2 A_{b, b+k} = 0$ ($1 \le k \le b$), and linear isomorphism $\mathfrak{se}(2b) \times \mathfrak{so}(b) \xrightarrow{\sim} \ker M_F(\mathbf{p}^*)$.

## 2. Independent Exact-Arithmetic Verification

Before reading the author's `verify.py`, I wrote an independent pure-stdlib zero-float verifier from `PROOF.md`:
`/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_clement.py`

Executed with `.venv/bin/python -B -W error -u`: **exit `0`**. Exact output:

```text
[PASS] b=2 d=4 |V|=10 |F|=30: exact rank_Q=29, nullity=11 (C(5,2)+C(2,2))
[PASS] b=3 d=6 |V|=15 |F|=69: exact rank_Q=66, nullity=24 (C(7,2)+C(3,2))
[PASS] b=4 d=8 |V|=20 |F|=124: exact rank_Q=118, nullity=42 (C(9,2)+C(4,2))
[PASS] b=5 d=10 |V|=25 |F|=195: exact rank_Q=185, nullity=65 (C(11,2)+C(5,2))
[PASS] b=6 d=12 |V|=30 |F|=282: exact rank_Q=267, nullity=93 (C(13,2)+C(6,2))
[PASS] Generic int embedding b=2 d=4: rank_Fp=29, nullity=11 == 11
[PASS] Generic int embedding b=3 d=6: rank_Fp=66, nullity=24 == 24
[PASS] Self AST audit clean: floats=0, divs=0, pows=0
ALL INDEPENDENT CHECK-1 CLEMENT SUITES PASSED
```

For each $b \in \{2, \dots, 6\}$, exact equality over $\mathbb{Q}$ (and $\mathbb{R}$) is squeezed by verifying (i) $M_F(\mathbf{p}^*) v = 0$ identically over $\mathbb{Z}$ for all $\binom{d+1}{2} + \binom{b}{2}$ basis vectors of $\mathfrak{se}(d) \times \mathfrak{so}(b)$ (plus linear independence mod $p = 10^9 + 7$), and (ii) $\operatorname{rank}_{\mathbb{F}_p}(M_F(\mathbf{p}^*)) = d|V| - \binom{d+1}{2} - \binom{b}{2}$. It also verified that removing $E^+$ ($H_{d,b}$ for $b = 2, 3, 4$) increases the exact nullity to $\binom{d+1}{2} + \binom{b+1}{2}$ (`13, 27, 46`).

## 3. Author `verify.py` Execution & AST Audit

Executed `.venv/bin/python -B -W error -u targets/clement-1308.3281-even-hyperbanana-nullity/verify.py`: **exit `0`**. Exact output:

```text
b=2 d=4 |V|=10 |F|=30 rk=29 nullity=11 (exact Z-kernel + F_p rank PASS)
b=3 d=6 |V|=15 |F|=69 rk=66 nullity=24 (exact Z-kernel + F_p rank PASS)
b=4 d=8 |V|=20 |F|=124 rk=118 nullity=42 (exact Z-kernel + F_p rank PASS)
b=5 d=10 |V|=25 |F|=195 rk=185 nullity=65 (exact Z-kernel + F_p rank PASS)
b=6 d=12 |V|=30 |F|=282 rk=267 nullity=93 (exact Z-kernel + F_p rank PASS)
Random embeddings b=2: 3/3 match nullity=11
Random embeddings b=3: 3/3 match nullity=24
Random embeddings b=4: 3/3 match nullity=42
AST_AUDIT: PASS (0 float, 0 complex, 0 Div, 0 Pow, 0 pow/float/complex calls)
```

External AST audit of `verify.py`:
`lines=279 floats=[] divs=[] pows=[] imports=[(19, ['ast']), (20, ['random'])] bad_names=[]`

## 4. Minor Non-Blocking Note

- In `verify.py` L254 (`verify_random_embeddings`), `rank_mod == expected_rk` gives $\operatorname{rank}_{\mathbb{Q}} \ge r$ directly, and combined with `PROOF.md` Step 1 ($\operatorname{rank}_{\mathbb{R}} \le r$ universally) establishes equality over $\mathbb{Q}$ and $\mathbb{R}$. Note also that `PROOF.md` uses 1-based basis indexing ($e_1, \dots, e_{2b}$) while `verify.py` uses 0-based indexing (`0..2b-1`), matching consistently.
