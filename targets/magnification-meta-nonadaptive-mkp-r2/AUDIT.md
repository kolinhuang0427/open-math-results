# Independent Audit Report — `magnification-meta-nonadaptive-mkp-r2`

- **Auditor:** `audit-1` (Pro, independent & blind to author commentary)
- **Audited UTC:** `2026-12-01T09:36:00Z`
- **Target:** `targets/magnification-meta-nonadaptive-mkp-r2/TARGET.md`
- **Candidate:** `targets/magnification-meta-nonadaptive-mkp-r2/COUNTEREXAMPLE.md` (with `verify.py`)
- **Primary Source:** `watch/snapshots/open-conjectures/conjectures/magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md` (git commit `63ab8e4b32124d356c09c4c80e429758b8965359`)
- **Independent Checker Report:** `targets/magnification-meta-nonadaptive-mkp-r2/notes/check-1.md` (with `notes/check-1-verify.py`)
- **Blindness Attestation:** Read **only** `CONJECTURE.md`, `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/check-1.md`, and `notes/check-1-verify.py`. Did **not** read any `notes/attack-*` or `notes/scout-*` files.

---

## VERDICT: PASS

**Recommended Label (per `CHARTER.md`):** **`written proof, internally audited`**
*(Specifically: an internally audited written proof establishing an explicit finite counterexample $(N, T, \varphi)$ at $N = 16^{11} \cdot 15^{10}$ and $T = 16 \cdot 15^{10} \cdot (16^{10} - 15^{10}) < N/2$, backed by exact arbitrary-precision integer verification in `verify.py` of the three parameter inequalities (1)–(3), analytic identities on $N \le 60$, and exhaustive conflict-free decoding across all $N!$ permutations for small instances $N \le 9$. Because $G_\varphi$ at $N \approx 1.01 \times 10^{25}$ cannot be materialized directly, `"written proof, internally audited"` is the accurate conservative `CHARTER.md` label rather than `"counterexample, verified by exact computation"`. As required by `CHARTER.md`, this internal audit is neither external peer review nor Lean formalization.)*

---

## 1. Statement Fidelity Check

Verified programmatically and by manual line-by-line inspection against `watch/snapshots/open-conjectures/conjectures/magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md`:

- **Formal Definitions (items 1–3):** Reproduced character-for-character verbatim in both `TARGET.md` (lines 34–48) and `COUNTEREXAMPLE.md` (lines 17–31).
- **Main Conjecture Statement:** Reproduced verbatim in `TARGET.md` (lines 52–56); `COUNTEREXAMPLE.md` (lines 35–38) reproduces the exact universally quantified integer inequality $\forall N \ge 2,\ \forall 1 \le T \le N - 1,\ \forall \varphi : [N] \to \binom{[N]}{\le T},\ 2^N \cdot \alpha(G_\varphi)^2 \le I_N^2 \cdot (T + 1)^N$ verbatim (omitting only the trailing parenthetical restatement `(equivalently, ...)` and adding a period after the display equation).
- **Quantifiers, domain, and model fidelity:**
  - $N = 16^{11} \cdot 15^{10} \ge 2$ is an integer.
  - $T = 16 \cdot 15^{10} \cdot (16^{10} - 15^{10})$ satisfies $1 \le T < N/2 \le N - 1$ (no restriction beyond $1 \le T \le N - 1$ exists in `CONJECTURE.md`).
  - $\varphi : [N] \to \binom{[N]}{\le T}$ assigns each $y \in [N]$ a fixed query subset $\varphi(y) \subseteq [N]$ of exact cardinality $T$, independent of $\pi$ (non-adaptive, and in fact strongly non-adaptive).
  - $G_\varphi$ adjacency uses strictly forward queries $\pi|_{\varphi(y)} = \tau|_{\varphi(y)}$ with $\pi^{-1}(y) \neq \tau^{-1}(y)$, and $I_N$ matches the exact sum $\sum_{k=0}^{\lfloor N/2 \rfloor} \frac{N!}{(N-2k)! 2^k k!}$ from `CONJECTURE.md` Definition 3.

---

## 2. Adversarial Line-by-Line Mathematical Verification

Every step of `COUNTEREXAMPLE.md` was checked independently from scratch for hidden hypotheses, domain/codomain inversions, forward-vs-inverse query leakage, edge cases, and algebraic/sign errors:

1. **Section 2.1 & Lemma 1 (Partition, Miss-Graph $H$, Selector $\varphi$):**
   - Base-$C$ expansion $\mathrm{id}: [C]^n \to [K]$ ($K = C^n$) is a bijection, so $\{A_a\}_{a \in [C]^n}$ partitions $[N]$ ($N = K m$) into $K$ pairwise disjoint blocks of size $m$.
   - $H = \{(a, b) \in [C]^n \times [C]^n : \forall r,\ a_r \neq b_r\}$ has cardinality $C^n (C - 1)^n$, with exactly $(C - 1)^n$ neighbors $b$ for every fixed $a$.
   - For $y \in A_a$, $\varphi(y) = \bigcup_{b : (a, b) \notin H} A_b$ has exact size $T = m (C^n - (C - 1)^n)$. Since $C \ge 2, n \ge 1 \implies 1 \le (C - 1)^n < C^n$, we have $1 \le m \le T \le N - m \le N - 1$.

2. **Section 2.2 & Lemma 2 (Bipartite Induced-Matching Partition):**
   - $\mathcal{P} = \binom{[C]}{2}^n$ has cardinality $R = \binom{C}{2}^n = (C(C-1)/2)^n$.
   - Every $(a, b) \in H$ satisfies $a_r \neq b_r$ for all $r$, hence belongs to $\mathcal{M}_P$ for the unique $P = (\{a_1, b_1\}, \dots, \{a_n, b_n\}) \in \mathcal{P}$; conversely every $(a, b) \in \mathcal{M}_P$ lies in $H$. Choosing $a_r \in \{p_r, q_r\}$ uniquely forces $b_r$, so $|\mathcal{M}_P| = 2^n$ and $R \cdot 2^n = |H|$.
   - **Induced-matching property:** For distinct $(a, b), (a', b') \in \mathcal{M}_P$, uniqueness of $b$ from $(a, P)$ forces $a \neq a'$, so $\exists r$ with $a_r \neq a'_r$. Since $a_r, a'_r, b'_r \in \{p_r, q_r\}$ (size $2$) and $b'_r \neq a'_r$, necessarily $a_r = b'_r$, so $(a, b') \notin H$, hence $A_{b'} \subseteq \varphi(y)$ for all $y \in A_a$. Completely airtight.

3. **Section 2.3 & Lemma 3 (Group-Sum Encoding and Independent Sets in $G_\varphi$):**
   - **Forward-query check:** $D_{a, b}(\pi) = \{(u, w) \in [m] \times [m] : \pi(\mathrm{id}(b) m + u) = \mathrm{id}(a) m + w\}$ inspects $\pi$ **only** on inputs in $A_b$; hence $D_{a', b'}(\pi)$ is completely determined by $\pi|_{A_{b'}}$ (no inverse queries used). Because $\pi$ is a bijection, $D_{a, b}(\pi)$ is always a partial bijection on $[m] \times [m]$.
   - **Alphabet count:** Choosing a $j$-subset of $[m]$ as domain, a $j$-subset of $[m]$ as codomain, and a bijection between them yields exactly $\binom{m}{j}^2 j!$ partial bijections of size $j$ (including $j = 0 \implies \emptyset$, count $1$). Thus $U = |\mathcal{U}| = \sum_{j=0}^{k_{\max}} \binom{m}{j}^2 j! \ge 1$.
   - **Well-definedness & non-adjacency:** For $\pi \in \mathcal{S}$, every $(a, b) \in H$ (and hence every $(a, b) \in \mathcal{M}_P \subseteq H$) has $D_{a, b}(\pi) \in \mathcal{U}$, so $\Phi(\pi)_P = \sum_{(a, b) \in \mathcal{M}_P} \mathrm{enc}(D_{a, b}(\pi)) \pmod U$ is well-defined for any bijection $\mathrm{enc}: \mathcal{U} \xrightarrow{\sim} \mathbb{Z}_U$.
   - Given $\pi, \tau \in \mathcal{B}_v$ and $y \in A_a$ with $\pi|_{\varphi(y)} = \tau|_{\varphi(y)}$, let $x = \pi^{-1}(y) \in A_b$:
     - Case 1 ($(a, b) \notin H$): $x \in A_b \subseteq \varphi(y) \implies \tau(x) = \pi(x) = y \implies \tau^{-1}(y) = x = \pi^{-1}(y)$.
     - Case 2 ($(a, b) \in H$): Let $P$ be the unique index with $(a, b) \in \mathcal{M}_P$. For every $(a', b') \in \mathcal{M}_P \setminus \{(a, b)\}$, Lemma 2(2) gives $A_{b'} \subseteq \varphi(y)$, so $\pi|_{A_{b'}} = \tau|_{A_{b'}}$, hence $D_{a', b'}(\pi) = D_{a', b'}(\tau)$. Canceling all other terms in the abelian group $\mathbb{Z}_U$ from $\Phi(\pi)_P = v_P = \Phi(\tau)_P$ yields $\mathrm{enc}(D_{a, b}(\pi)) = \mathrm{enc}(D_{a, b}(\tau))$, hence $D_{a, b}(\pi) = D_{a, b}(\tau)$ by bijectivity of $\mathrm{enc}$. Since $(u_0, w_0) \in D_{a, b}(\pi) = D_{a, b}(\tau)$, we get $\tau(x) = y \implies \tau^{-1}(y) = x = \pi^{-1}(y)$.
   - Therefore every fiber $\mathcal{B}_v$ is an independent set in $G_\varphi$, and pigeonhole over the $U^R$ fibers gives $\alpha(G_\varphi) \ge |\mathcal{S}| / U^R$.

4. **Section 3 (Lemmas 4, 5, 6):**
   - **Lemma 4:** $S_N \setminus \mathcal{S} = \bigcup_{(a, b) \in H} E_{a, b}$. Every $\pi \in E_{a, b}$ contains at least one size-$r$ partial bijection $D \subseteq D_{a, b}(\pi)$ ($r = k_{\max} + 1$, $1 \le r \le m \le N$). Each fixed size-$r$ partial bijection specifies $\pi$ on $r$ distinct inputs in $A_b$ to $r$ distinct outputs in $A_a$, extending to exactly $(N - r)!$ permutations in $S_N$. Union bound over $\binom{m}{r}^2 r!$ choices of $D$ and $|H|$ pairs $(a, b)$ gives $|E_{a, b}| \le \binom{m}{r}^2 r! (N - r)! = N! \binom{m}{r}^2 / \binom{N}{r}$ and $|\mathcal{S}| \ge N!(1 - |H|\binom{m}{r}^2/\binom{N}{r})$. Exact!
   - **Lemma 5:** For $N \ge 1$ and $x = \sqrt{N} > 0$, all Maclaurin terms of $e^x$ and $e^{x^2/2}$ are strictly positive. Truncating to $a \le N$ and $j \le \lfloor N/2 \rfloor$ strictly decreases the product; keeping only cross-terms $a = N - 2j \in \{0, \dots, N\}$ (valid for both even and odd $N$) gives $e^{\sqrt{N} + N/2} > x^N \sum_{j=0}^{\lfloor N/2 \rfloor} \frac{1}{(N-2j)! 2^j j!} = N^{N/2} I_N / N!$. Dividing by $N^{N/2} > 0$ and squaring positive reals yields $(N!)^2 > I_N^2 (N/e)^N e^{-2\sqrt{N}}$. Exact!
   - **Lemma 6:** $e > 1 + 1 = 2$ and $(4+j)! = 24 \prod_{s=1}^j (4+s) \ge 24 \cdot 5^j$ (strict for $j \ge 2$) give $e < \frac{8}{3} + \frac{1}{24} \cdot \frac{5}{4} = \frac{261}{96} = \frac{87}{32}$. Exact!

5. **Section 4 (Concrete Witness & Steps 1–6):**
   - Exact parameters $(C, n, \mu, k_{\max}) = (16, 10, 16, 57)$ satisfy all domain constraints ($N = 16^{11} \cdot 15^{10} \ge 2$, $1 \le T < N/2 < N - 1$, $r = 58 \le m$, $D = 8192$, exact divisibility $2 R D = N$).
   - Every algebraic step in Steps 1–6 (lines 176–187) was verified for sign, positivity, and exponent accuracy:
     - (1) + Lemma 4 + Lemma 3 $\implies 2^N \alpha(G_\varphi)^2 \ge 2^N (N!)^2 / (4 U^{2R})$.
     - Lemma 5 $\implies 2^N \alpha(G_\varphi)^2 > I_N^2 (T+1)^N \cdot \frac{(2N/(e(T+1)))^N}{4 e^{2\sqrt{N}} U^{2R}}$.
     - Lemma 6 ($e > 2$) + (2) ($R \ge 2$, $N \le (R-1)^2 \implies 2\sqrt{N} + 2 \le 2R$) $\implies 4 e^{2\sqrt{N}} < e^{2\sqrt{N}+2} \le e^{2R}$.
     - $N = 2 R D$ gives the exact $(2R)$-th power factorization $\left(\frac{(2N/(e(T+1)))^D}{e U}\right)^{2R}$.
     - Lemma 6 ($0 < e < 87/32 \implies 1/e > 32/87$) + (3) ($32(64N)^D > 87 U (87(T+1))^D$) gives base $> 1$ (indeed $> 2^{498}$), hence raising to $2R$ gives ratio $> 2^{498 \cdot 2R} > 2^{6 \times 10^{23}} > 1$ and $2^N \alpha(G_\varphi)^2 > I_N^2 (T+1)^N$.

---

## 3. Audit of Verification Scripts & Independent Computation

1. **Inspection of `verify.py` for loopholes:**
   - Pure Python arbitrary-precision `int` and `Fraction` arithmetic; zero floating-point operations.
   - No swallowed exceptions, no skipped assertions, no weakened proxy inequalities; returns exit code `1` on any failure and prints `PASS` only when every check succeeds.
   - Directly computes $U$ via two independent methods and verifies exact inequalities (1)–(3), analytic Lemmas 5–6, and exhaustive conflict-free decoding across all $N!$ permutations for $(2,2,1,1)$, $(2,2,2,2)$, $(2,2,2,1)$, and $(3,2,1,1)$.
2. **Direct execution observed by `audit-1`:**
   - `.venv/bin/python targets/magnification-meta-nonadaptive-mkp-r2/verify.py` → exit `0`, final line `PASS`.
   - `.venv/bin/python -W error targets/magnification-meta-nonadaptive-mkp-r2/notes/check-1-verify.py` → exit `0`, final line `PASS`.
3. **Independent auditor cross-check (verbatim match + exact integers + explicit forward-query decoder including $n = 3$):**
   - Confirmed exact verbatim match of Formal Definitions and Conjecture Statement against `CONJECTURE.md`.
   - Independently verified every printed integer, bit length (`U`: 4656, `(1)`: 4556 vs 4558, `(2)`: 84 vs 139, `(3)`: 729658 vs 729159, 499-bit margin), and exact ratio bound `lhs3 > 2**498 * rhs3` with `498 * 2 * R = 6.1670e23 > 6e23`.
   - Independently implemented an explicit deterministic forward-query-only decoder $R_{y, v}(\pi|_{\varphi(y)})$ (forgetting $\pi$ and reading strictly `obs[x] = pi[x]` for $x \in \varphi(y)$) and verified exact recovery of $\pi^{-1}(y)$ for **every** $y \in [N]$ and **every** balanced permutation $\pi \in \mathcal{S}$ on:
     - $(C=2, n=3, m=1, k_{\max}=1)$ ($N = 8$, $3$-dimensional hypercube, $|\mathcal{S}| = 40{,}320$, $0$ failures);
     - $(C=2, n=2, m=2, k_{\max}=1)$ ($N = 8$, nontrivial cap $k_{\max} < m$, $|\mathcal{S}| = 35{,}088$, $0$ failures);
     - $(C=3, n=1, m=2, k_{\max}=1)$ ($N = 6$, nontrivial cap $k_{\max} < m$, $|\mathcal{S}| = 488$, $0$ failures).

---

## 4. Non-Fatal Expository Notes (No Mathematical Gaps)

1. **Trailing parenthetical omitted in blockquote (`COUNTEREXAMPLE.md` lines 35–38):** `COUNTEREXAMPLE.md` quotes the exact integer inequality of `CONJECTURE.md` verbatim while omitting the trailing parenthetical equivalence `(equivalently, \alpha(G_\varphi) \le ...)` (which is reproduced verbatim in `TARGET.md`). No mathematical drift.
2. **Label calibration (`COUNTEREXAMPLE.md` line 7):** Line 7 describes the result as a counterexample verified by exact-integer computation and self-contained proof. Under `CHARTER.md`'s standard labels, **`written proof, internally audited`** should be used in `RESULTS.md` (with the verification command `.venv/bin/python targets/magnification-meta-nonadaptive-mkp-r2/verify.py` and an explicit note that the finite witness at $N = 16^{11} \cdot 15^{10}$ is proved analytically and verified via exact integer inequalities + exhaustive small-$N$ checks rather than materialized entrywise).
