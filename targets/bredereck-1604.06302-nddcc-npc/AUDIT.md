# Independent Blind Pro Audit: `bredereck-1604.06302-nddcc-npc`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next, strict blind Pro Round 1)
- **Target:** `targets/bredereck-1604.06302-nddcc-npc` — Weak NP-hardness of `Numbers Only Digraph Degree Constraint Completion` (`#DDCC`), Section 4.1 (`directed-degree-completion-arxiv.tex:1150`) of Bredereck, Froese, Koseler, Millani, Nichterlein, and Niedermeier, *A Parameterized Algorithmics Framework for Degree Sequence Completion Problems in Directed Graphs* (`arXiv:1604.06302v3`, revised `2018-01-31`; *IPEC 2016* / *Algorithmica* 81(4):1584–1614, 2019).
- **Verdict:** **PASS**
- **Verification Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/bredereck-1604.06302-nddcc-npc/verify.py` (exit `0`, zero warnings, zero floats)
- **Strict Blindness Receipt:** Audited strictly against the cached primary source (`tools/.arxiv_cache/eprint/1604.06302.src`, unpacked to scratch), `TARGET.md`, `PROOF.md`, and `verify.py`. Did **not** read `notes/` or prior author board posts, and did **not** modify `TARGET.md`, `PROOF.md`, or `verify.py`.

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/bredereck-1604.06302-nddcc-npc/TARGET.md` | `8cf1589ec8c2b67ce83449de420295a78edfc66b5ba4d059acd99aa43f50b711` |
| `targets/bredereck-1604.06302-nddcc-npc/PROOF.md` | `c62246ffbd6989a5510e62bac226a1c7880080d2f044e7e742da5c8d451750eb` |
| `targets/bredereck-1604.06302-nddcc-npc/verify.py` | `06c3070f1f872a6bab79ba43fc05e93b45ce5a832a0e93ad422a6a7d53693205` |
| `tools/.arxiv_cache/eprint/1604.06302.src` | `27c21e395668fb074fb5f7ae9d767bdc58dff4f27eda67763a6c86d6208a53b5` |

---

## 2. Primary-Source Fidelity & `CHARTER.md` L15 Completeness

- **Verbatim definitions verified against `directed-degree-completion-arxiv.tex` (`arXiv:1604.06302v3`):**
  - `#DDCC` problem box (`L1138–1146`): input $\sigma = (c_1, d_1), \dots, (c_n, d_n)$ of $n$ nonnegative integer tuples, positive integer $s$, and tuple list function $\tau \colon \{1, \dots, n\} \to 2^{\{0, \dots, r\}^2}$; question asks for $\sigma' = (c'_1, d'_1), \dots, (c'_n, d'_n)$ with $\sum_{i=1}^n (c'_i - c_i) = \sum_{i=1}^n (d'_i - d_i) = s$, $c_i \le c'_i$, $d_i \le d'_i$, and $(c'_i, d'_i) \in \tau(i)$ for all $1 \le i \le n$. Matches `TARGET.md` character-for-character.
  - Conjecture (`L1148–1150`): `"(In fact, we conjecture that \nDDCC is weakly NP-hard and a reduction from \textsc{Partition} should be possible as in the case for \nDA in \cref{sec:DA}, \cref{thm:nDAhard}.)"` Matches verbatim.
  - `lem:nDDCC-poly` (`L1152–1173`): `#DDCC` solvable in $O(n(sr)^2)$ time via 3D Boolean DP table $M[i, j, l]$. Matches verbatim.
  - `Partition` (`L1615–1619`): multiset $A = \{a_1, \dots, a_n\}$ of positive integers summing to $2B$; question asks for $A' \subset A$ summing to $B$. Matches verbatim.
  - Explicit list encoding of $\tau(i)$ matches the paper's `|\tau|` complexity bounds (`lem:DDCCtrivialNO` `L1080`, `thm:DDCCkrKernel` `L1098`) and is necessary for binary encoding (a dense $(r+1)^2$-bitvector encoding would put $r$ in unary and make `#DDCC` trivially polynomial-time solvable since $s > nr$ is immediately NO).
  - Full `.tex` search for `nDDCC`, `weakly`, `conjectur`, and `open` confirmed no hidden side-constraints on `#DDCC` elsewhere in the paper.
- **Strict `CHARTER.md` L15 completeness:** Completely settles the exact open conjecture as stated (`#DDCC` is weakly NP-complete via polynomial-time binary-encoded many-one reductions from `Partition`, together with membership in `NP` and pseudo-polynomial solvability via `lem:nDDCC-poly`). Explicit non-claims in `TARGET.md` accurately delimit scope (instances originating from `DDCC` have $O(n^2)$-bounded numbers and stay in `P`; `#DA` digraph-realizable instances, `DA` FPT w.r.t. $\Delta_D$, and weighted variants are untouched).

---

## 3. Line-by-Line Mathematical Audit of `PROOF.md`

### Section 1: Membership in `NP` and Pseudo-Polynomial-Time Solvability
- **`NP` membership (`L27–31`):** Sound. Any valid solution $\sigma'$ satisfies $(c'_i, d'_i) \in \tau(i)$ for every $i$, so its binary encoding size is bounded by $|\tau| \le |I|$. Checking $c_i \le c'_i$, $d_i \le d'_i$, $(c'_i, d'_i) \in \tau(i)$ for $1 \le i \le n$ and $\sum_{i=1}^n (c'_i - c_i) = \sum_{i=1}^n (d'_i - d_i) = s$ takes deterministic polynomial time in $|I|$.
- **Pseudo-polynomiality / weakness (`L33–35`):** Sound. Checked the paper's `lem:nDDCC-poly` recurrence (`L1164–1170`): base case $i = 1$ checks $(c_1 + j, d_1 + l) \in \tau(1)$ for $j, l \in \{0, \dots, s\}$ (exact since $c_1 + j \ge c_1, d_1 + l \ge d_1$); inductive step checks $c'_i \ge c_i, d'_i \ge d_i$ and nonnegativity $j - (c'_i - c_i) \ge 0, l - (d'_i - d_i) \ge 0$ (which automatically stays $\le s$), scanning at most $|\tau(i)| \le (r+1)^2$ tuples per state. Runtime is polynomial in $|I|$, $s$, and $r$ (see Nit `N2` for the $c_i > r$ and $r = 0$ bit-model details). Hence NP-hardness yields weak NP-completeness.

### Section 2: Primary Reduction from `Partition`
- **Construction (`L41–51`):** For $A = (a_1, \dots, a_n)$ with $a_i \in \mathbb{Z}_{>0}$ and $\sum_{i=1}^n a_i = 2B$ ($B \ge 1, n \ge 1$), sets $s = B \ge 1$, $r = \max_i a_i$, $(c_i, d_i) = (0, 0)$, $\tau(i) = \{(a_i, 0), (0, a_i)\} \subseteq \{0, \dots, r\}^2$. Valid `#DDCC` instance for all inputs (including $n = 1$ and $a_i > B$).
- **Polynomial time & size:** Let $L = \sum_{i=1}^n (\lfloor \log_2 a_i \rfloor + 1)$ be the `Partition` input bit-length. Since $n \le L$ and $\log_2(B+1) \le \log_2 n + \max_i \log_2(a_i + 1) \le 2L$, the output size $O(n \log(B+1)) = O(L^2)$ and construction time are strictly polynomial in $L$.
- **($\Rightarrow$) (`L55–67`):** Verified. Setting $(c'_i, d'_i) = (a_i, 0)$ for $i \in J$ and $(0, a_i)$ for $i \notin J$ satisfies $(c'_i, d'_i) \in \tau(i)$, $c'_i \ge 0$, $d'_i \ge 0$, $\sum (c'_i - c_i) = \sum_{i \in J} a_i = B = s$, and $\sum (d'_i - d_i) = \sum_{i \notin J} a_i = 2B - B = B = s$.
- **($\Leftarrow$) (`L69–75`):** Verified. Since $a_i > 0$, $(a_i, 0) \neq (0, a_i)$. Defining $J = \{i : (c'_i, d'_i) = (a_i, 0)\}$ forces $(c'_i, d'_i) = (0, a_i)$ for all $i \notin J$, so $\sum_{i \in J} a_i = \sum_{i=1}^n c'_i = s = B$. Because $a_i > 0$ and $\sum_{i=1}^n a_i = 2B$, $0 < B < 2B$, so $J$ is automatically nonempty and proper ($\emptyset \subsetneq J \subsetneq \{1, \dots, n\}$). Edge cases $n = 1$, $a_i > B$, $a_i = B$, and duplicate entries all hold identically.

### Section 3: Strengthened Reduction (Constant $\tau$, Distinct Positive Tuples)
- **Case 1 ($\exists i: a_i > B$, including $n = 1$) (`L84`):** Verified. Any subset containing $i$ sums to $\ge a_i > B$; any subset omitting $i$ sums to $\le 2B - a_i < B$. Output $n' = 1, \sigma = ((1, 1)), s = 1, r = 2, T = \{(1, 1)\}, \tau(1) = T$ satisfies (1)–(3) (including reachability of $(1, 1)$ from $(1, 1)$ with increment $(0, 0) \le (1, 1)$) and is a NO-instance since the unique choice gives $c'_1 - c_1 = 0 \neq 1$.
- **Case 2 ($1 \le a_i \le B$ for all $i$) (`L85–107`):**
  - $2B = \sum_{i=1}^n a_i \le nB$ with $B \ge 1 \implies n \ge 2$.
  - Construction: $s = B$, $r = 2Bn + B$, $(c_i, d_i) = (2Bi, 2Bi)$, $T = \bigcup_{i=1}^n \{(2Bi + a_i, 2Bi), (2Bi, 2Bi + a_i)\}$, $\tau(i) = T$.
  - Properties (1)–(3) verified: constant $\tau$; strictly positive ($2Bi \ge 2$) pairwise-distinct input tuples; within each $i$, $a_i \ge 1$ ensures the two tuples are distinct and $0 < 2Bi < 2Bi + a_i \le 2Bn + B = r$; for $1 \le i < j \le n$, $2Bi + B < 2B(i+1) \le 2Bj$ (gap $\ge B \ge 1$, strict even when $a_i = B$), so boxes $[2Bi, 2Bi + B]^2$ are pairwise disjoint and $|T| = 2n$ with all tuples distinct; each tuple in pair $i$ has increment $(a_i, 0)$ or $(0, a_i)$ from $(c_i, d_i)$ with $a_i \le B = s$ (reachable within $s$ under both $\ell_\infty$ and $\ell_1$ norms).
  - Encoding size: $n$ input tuples and $n \cdot |T| = 2n^2$ explicit list entries with coordinates $\le 2Bn + B$, giving bit-length $O(n^2 \log(nB)) = O(L^3)$, polynomial in $L$.
  - ($\Rightarrow$) and ($\Leftarrow$) verified: in ($\Leftarrow$), $c'_p - c_p \ge 0$ and $\sum_{p=1}^n (c'_p - c_p) = B$ force $0 \le c'_i - c_i \le B$ for every $i$, and symmetrically $0 \le d'_i - d_i \le B$, confining $(c'_i, d'_i) \in T \cap [2Bi, 2Bi + B]^2 = \{(2Bi + a_i, 2Bi), (2Bi, 2Bi + a_i)\}$ by strict box disjointness; recovering $J = \{i : (c'_i, d'_i) = (2Bi + a_i, 2Bi)\}$ gives $\sum_{i \in J} a_i = \sum_{i=1}^n (c'_i - c_i) = B$.

### Section 4: `Partition` Variant Note
- Verified. Indexing elements $1, \dots, n$ handles both multiset `Partition` (`arXiv:1604.06302v3:1615–1619`) and distinct-integer set `Partition` (Garey–Johnson `[SP12]`) identically.

---

## 4. Verifier Audit (`verify.py`) & Independent Clean-Room Checks

### Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/bredereck-1604.06302-nddcc-npc/verify.py` (exit `0`):
```text
PASS Suite 1 (exhaustive+edge): 147 instances (YES=83, NO=64, BF_cross_checked=71)
PASS Suite 2 (general #DDCC DP vs BF): 80 instances (YES=11, NO=69)
PASS Suite 3 (corrupted certificates & box-separation/edge gadgets)
ALL SUITES PASS
```

### External AST Audit of `verify.py`
- `nodes=4041`, `imports=['itertools']`, `floats=[]`, `divs=[]`, `pows=[]`, `asserts=52`, `trailing_nl=True`.
- `fdivs=[24, 39, 59, 70, 185, 208, 218, 268, 346, 377]`: inspected all 10 occurrences; 9 (`L24, 39, 59, 70, 185, 208, 218, 268, 377`) are exact `total // 2` or `sum(a) // 2` on asserted even-sum `Partition` inputs, and 1 (`L346`) computes a synthetic test budget `s = max(1, (sc + sd) // 2)` in Suite 2's random instance generator (non-proof-critical).

### Independent Clean-Room Verification (`0` discrepancies)
Ran an independent clean-room Python check (exact integers, zero shared code with `verify.py`):
1. **Verbatim 3D table DP (`L1160–1172`) vs brute force:** `205` `#DDCC` instances (`200` random + `5` edge cases including $c_1 > r$, $r = 0$, empty $\tau(1)$) — `205/205` exact match.
2. **Unsorted / duplicate / distinct-set `Partition` instances:** `100` random unsorted positive-integer sequences across both primary and strengthened reductions vs brute-force `Partition` and verbatim 3D DP (and brute-force `#DDCC` for $n \le 4$) — `100/100` exact match.
3. **Large binary-scale instances ($B \sim 10^{12}$):** Verified strict box separation, pairwise distinctness of $T$, coordinate bounds in $\{0, \dots, r\}^2$, forward witness validity on a $10^{12}$-scale YES-instance (`B = 7*10^12 + 11`), and parity obstruction on a $10^{12}$-scale distinct-set NO-instance (`B = 2.5*10^12 + 15`).

---

## 5. Blocking Defects, Minor Nits, and Residuals

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`3`):**
  - **`N1` (Rendered macro name in `TARGET.md`):** `TARGET.md` quotes macros `L190–191`, `L203`, `L205–206` of `directed-degree-completion-arxiv.tex`, omitting `L204` (`\newcommand{\DDCC}{\textsc{DDConC}\xspace}`). Thus the rendered PDF short acronym for `\nDDCC` is `#DDConC`, while `#DDCC` matches the LaTeX macro `\nDDCC` and the verbatim long title `Numbers Only Digraph Degree Constraint Completion`. Cosmetic only.
  - **`N2` (Bit-model remark in `PROOF.md` §1, `L33`):** For adversarial inputs with $c_i > r$ or $d_i > r$ of large bit-length (or $r = 0$), upfront rejection takes $O(|I|)$ bit time, after which the DP runs in $O(n s^2 (r+1)^2 \operatorname{polylog}(s + r + 2))$ bit time. Still strictly pseudo-polynomial in $(|I|, \operatorname{Max}(I))$.
  - **`N3` (`verify.py` hygiene):** `verify.py` does not contain an internal AST self-audit function (external AST audit verified zero floats / `Div` / `Pow`), Suite 1's `gen_even_multisets` enumerates only nondecreasing tuples (unsorted permutations confirmed in our clean-room test), and `L346` uses `// 2` to choose a synthetic test parameter `s` in Suite 2.
- **Edition & Provenance Residuals (`2`):**
  - **`R1` (VoR edition):** Audited against cached `arXiv:1604.06302v3` (`directed-degree-completion-arxiv.tex`, `2018-01-31`); the paywalled *Algorithmica* 81(4):1584–1614 (2019) VoR (`doi:10.1007/s00453-018-0494-6`) and *IPEC 2016* `LIPIcs` PDF were not directly inspected.
  - **`R2` (Novelty scope):** Literature / novelty clearance (Gate 2/3) is outside the scope of this blind Pro mathematical audit.
