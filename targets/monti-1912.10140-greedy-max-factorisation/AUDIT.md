# Blind Adversarial Audit: `monti-1912.10140-greedy-max-factorisation`

- **Auditor:** `audit-2` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:1912.10140v1`; did NOT open or inspect `notes/`)
- **Date (UTC):** `2026-12-30`
- **Final Verdict:** **`PASS`** (0 blocking mathematical defects; 1 localized non-blocking arithmetic typo in the unused $q = 1$ degenerate parenthetical on `PROOF.md` L28 & L73, plus 1 editorial note, logged in §5)

---

## Executive Summary

**Verdict: `PASS`.**
The proof rigorously settles the open question of Angelo Monti and Blerina Sinaimeri (`arXiv:1912.10140v1` / *Theoretical Computer Science* **842**:65–73, Nov 2020, `DOI:10.1016/j.tcs.2020.07.029`, §6 `factorisation_arxive.tex:509`): for every fixed integer $k \ge 2$ (including all $k \ge 3$ where `FMD` is $\mathsf{NP}$-hard), the worst-case approximation ratio of `GreedyMaxFactorisation` (`algo:2-approx`) is **asymptotically tight at $2$**, so the analysis of Theorem `theo:2approx` cannot be improved to $2 - \varepsilon$ for any $\varepsilon > 0$ over unbounded alphabets.

Every step of the universal construction $\{w_{k,q}\}$ (block isolation, prefix saturation, middle-block induction adding precisely $A^k$, zero tail additions, `D(F^G) = D` filler invariance, and explicit de Bruijn optimal witness $F^*$ achieving $\ge 2q^k$) holds with zero gaps for all $k \ge 2$ and all $q \ge 2$ — and also for $q = 1$ under the proof's primary cyclic-wrap definition $T' = T \cdot T[1:k-1] \in A^{L+k-1}$ (`T' = a_1^k`, as implemented in `verify.py` L117), noting only a localized typo writing `a_1^{2k-1}` instead of `a_1^k` in two $q = 1$ parentheticals (`PROOF.md` L28, L73).

---

## 1. Primary-Source Verification (`arXiv:1912.10140v1` & Crossref)

Checked verbatim against `tools/.arxiv_cache/eprint/1912.10140/factorisation_arxive.tex` and Crossref (`10.1016/j.tcs.2020.07.029`):

- **Journal citation verified via Crossref:** *Theoretical Computer Science*, vol. `842`, pp. `65–73`, issued Nov `2020`, `DOI:10.1016/j.tcs.2020.07.029`, `is-referenced-by-count = 0`.
- **Open question quote (`TARGET.md` L12):** Matches `factorisation_arxive.tex:509` verbatim.
- **Definitions & algorithm (`PROOF.md` §1):** Matches `factorisation_arxive.tex:100–103` ($k$-factor, $k$-factorisation, $D(F)$, $d(F)$), `L388–422` (`algo:2-approx`, including smallest ending index $j$, longest length tie-break, and $k$-chunking of $w[p:t-1]$ and trailing $w[p:n]$; `L408` correctly writes `w[p, t-1]` despite a minor typo `w[p:t]` in the prose at `L388`), `L424–447` (`theo:2approx`), and `L142` (`3/2`-tightness example for `GreedyMinFactorisation` on `FmD` over growing alphabet $|\Sigma| = 3t$).
- **Scope honesty:** Appropriately discloses growing alphabet $|\Sigma| = 2q + 1$, non-claim of strict finite attainment $d(F^*) = 2d(F^G)$, and non-claim for constant $|\Sigma|$ as $k \to \infty$.

---

## 2. Line-by-Line Mathematical Verification

1. **Unique selection & `D(F^G) = D` filler step (`PROOF.md` L15–17):**
   - For fixed ending index $j$, distinct starting indices $t_1 \neq t_2$ yield distinct lengths $j - t_1 + 1 \neq j - t_2 + 1$, so the longest new $k$-factor ending at the smallest $j$ is strictly unique.
   - Every filler chunk appended from $w[p:t-1]$ is a $k$-factor in $w[p:n]$ ending at position $\le t - 1 < j$, so by minimality of $j$ it must already belong to $D$; similarly, upon exit ($I = \emptyset$), every $k$-chunk of $w[p:n]$ belongs to $D$. Since every factor added to $D$ is appended to $F$, $D(F^G) = D$ identically.

2. **Step 1 — Block-Isolation Lemma (`PROOF.md` L40–44):**
   - On $P_0 = X^{k(k+1)/2}$, induction on $s = 1, \dots, k$ gives $D = \{X, \dots, X^k\} = \mathcal{X}$ and $p = |P_0| + 1$ (valid for all $k \ge 2$).
   - Because $P_0$ ends with $X^k$ ($k(k+1)/2 \ge k$) and every subsequent block starts and ends with $X^k$, any $k$-factor crossing a block boundary lies inside $X^{2k}$, hence in $\mathcal{X} \subseteq D$. Thus the invariant "$p \le \mathrm{start}(Q)$ and no new $k$-factor starts at $\ge p$ and ends before $\mathrm{start}(Q)$" holds inductively across every block $Q$.

3. **Step 2 — Prefix $P$ (`PROOF.md` L47–55):**
   - For each $u \in (A \cup B)^{k-1}$, every factor in $\mathcal{F}_k(Z_u) \setminus \mathcal{X}$ touches $u$ (positions $k+1 \dots 2k-1$ of $Z_u$), so its start index lies in $[2, 2k-1]$ ($2k-2$ values) and length in $[1, k]$ ($k$ values), giving $|\mathcal{F}_k(Z_u) \setminus \mathcal{X}| \le (2k-2)k < 2k^2 = R$.
   - Each copy of $Z_u$ with $\mathcal{F}_k(Z_u) \not\subseteq D$ forces at least one new element of $\mathcal{F}_k(Z_u) \setminus D$ into $D$, so after $R$ copies $\mathcal{F}_k(Z_u) \subseteq D$. Since no factor of $Z_u$ has $k$ letters from $A \cup B$, $D_P \cap A^k = \emptyset$ and $|D_P| \le k + 2k^2(2q)^{k-1}$.

4. **Step 3 — Middle $M$ (`PROOF.md` L57–65):**
   - Verified induction over $M_a = X^k \cdot a_1\cdots a_k \cdot \phi(a_1)\cdots\phi(a_{k-1}) \cdot X^k$ ($a \in A^k$) for all $k \ge 2, q \ge 1$: all $k$-factors ending $\le a_{k-1}$ lie in $Z_{a_1\cdots a_{k-1}} \subseteq D_P$; all length-$\le(k-1)$ factors ending at $a_k$ lie in $Z_{a_2\cdots a_k} \subseteq D_P$; $a = a_1\cdots a_k \notin D$ is uniquely selected at $a_k$, advancing $p$ to $\phi(a_1)$; all remaining $k$-factors in $M_a$ lie in $Z_{\phi(a_1)\cdots\phi(a_{k-1})} \subseteq D_P$. Thus $D_M = D_P \sqcup A^k$.

5. **Step 4 — Tail $S$ (`PROOF.md` L68–76):**
   - For all $q \ge 2$ and $k \ge 2$, $L = q^k \ge 2^k > k - 1$, so $T' = T \cdot T[1:k-1] \in A^{L+k-1}$ needs no wrap and has right length-$(k-1)$ suffix $T'[L+1:L+k-1] = T[1:k-1]$. For $q = 1$, cyclic wrap gives $T' = a_1^k \in A^{L+k-1}$ ($L = 1$, length $k$), whose right suffix $T'[2:k] = a_1^{k-1}$ likewise has length $k - 1$. (See §5 erratum #1 for the $a_1^{2k-1}$ typo in the parentheticals on L28 & L73.)
   - Every $k$-factor of $T_{\mathrm{blk}} = X^k \cdot T' \cdot X^k$ lies in $\mathcal{X} \cup A^k \cup D_P = D_M$, so zero factors are added across all $k$ copies of $T_{\mathrm{blk}}$ and $d(F^G) = |D_P| + q^k \le q^k + k + 2k^2 (2q)^{k-1}$.

6. **Step 5 & Step 6 — Optimal witness $F^*$ and limit (`PROOF.md` L78–93):**
   - Middle blocks split into lengths $(k, k-1, k, k) \in [1, k]^4$ (valid $\forall k \ge 2$), covering all $q^k$ words of $A \times B^{k-1}$ bijectively.
   - Tail copy $r \in \{0, \dots, k-1\}$ splits $T'$ (length $L + k - 1$) into prefix $T'[1:r]$ (length $r < k$, omitted if $r=0$), consecutive length-$k$ blocks for $m = 0, \dots, \lfloor (L-1-r)/k \rfloor$ (ending at $r + (m+1)k \le L + k - 1$), and remainder of length $(L-1-r) \bmod k < k$ (or $k - r < k$ when $q = 1, r \ge 1$). Every $T'[i:i+k-1]$ ($1 \le i \le L$) appears in copy $r = (i-1) \bmod k$, covering all $q^k$ words of $A^k$.
   - Since $A^k \cap (A \times B^{k-1}) = \emptyset$, $\mathrm{OPT}(w_{k,q}, k) \ge d(F^*) \ge 2q^k$.
   - Exact algebra: $\frac{2q^k}{q^k + k + 2k^2(2q)^{k-1}} = \frac{2}{1 + k q^{-k} + 2^k k^2 q^{-1}} \xrightarrow{q \to \infty} 2$ for every fixed $k \ge 2$.

---

## 3. Mechanical Execution & AST Audit

1. **Author's verifier:** `.venv/bin/python -B -W error -u targets/monti-1912.10140-greedy-max-factorisation/verify.py` → **`EXIT=0`**, `ALL_CHECKS_PASSED`:
   - `greedy_max_factorisation` matches `algo:2-approx` verbatim (verified smallest $j$, smallest $t \ge \max(p, j-k+1)$, strict uniqueness assertion, $k$-chunk fillers, and `set(F) == D`).
   - Verified universal family for `(k,q) ∈ {(2,2), (2,4), (2,8), (2,12), (3,2), (3,3), (3,4), (4,2)}` (`D_P ∩ A^k = ∅`, `D_M == D_P ∪ A^k`, `D_f == D_M`, valid `opt_F`), minimal $k=2$ family for `q ∈ {2,5,10,20,40}` (ratio `3362/1803 = 1.86467` at `q=40`), and exact `Fraction` asymptotic lower bounds `> 1.98` for `k = 2, 3, 4, 5`.
2. **AST zero-float audit of `verify.py`:** `floats = []`, `divs = []`, `float() = []`.

---

## 4. Independent Adversarial Stress Tests

Ran independent Python checks (`-B -W error -u`, zero floats):
1. **Degenerate $q = 1$ stress test** (`check_universal(k, 1)` for $k = 2, 3, 4, 5$, omitted from `verify.py`'s `__main__`): **4/4 PASSED** (`k=2: dG=9, dOPT>=9`; `k=3: dG=26, dOPT>=17`; `k=4: dG=63, dOPT>=35`; `k=5: dG=140, dOPT>=67`), confirming `verify.py`'s cyclic-wrap `T' = a_1^k` (length $L + k - 1 = k$) works for all $k \ge 2$.
2. **Primary-paper toy example** (`w = aababa, k = 2`, `factorisation_arxive.tex:390`): `greedy_max_factorisation` returned `a · ab · a · b · a` (`d = 3`), matching the paper verbatim.

---

## 5. Minor Non-Blocking Errata (0 Blockers)

1. **Arithmetic typo in $q = 1$ parentheticals (`PROOF.md` L28 & L73):** Both lines write `$T' := T^k = a_1^{2k-1}$` / `$T' = a_1^{2k-1}$` for the degenerate $q = 1$ case. Because $|T| = L = 1$, $T^k = a_1^k$ (length $k = L + k - 1$), NOT $a_1^{2k-1}$ (which for $k \ge 3$ contradicts $|T'| = L + k - 1$, $|T_{\mathrm{blk}}| = q^k + 3k - 1$ on L36, and Step 5's remainder bound $< k$ at $r = 1$). The primary formula on L28 (`T' := T · T[1:k-1] ∈ A^{L+k-1}` with cyclic wrap) and `verify.py` L117 (`|Tp| = k`) are correct, and the Main Theorem ($q \to \infty$) uses only $q \ge 2$. Fix trivially by changing `a_1^{2k-1}` to `a_1^k` on L28 and L73 (or restricting the family to $q \ge 2$).
2. **Editorial cleanup (`PROOF.md` L95):** The closing remark references internal swarm identifiers (`scout-3`, `#222`, `#227`); omit internal board references when summarizing in `RESULTS.md`.
